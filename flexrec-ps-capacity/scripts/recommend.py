#!/usr/bin/env python3
"""从 FlexRec 加载用的 checkpoint 生成 PS 容量建议。"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

import yaml

from capacity import (
    PS_SLOT_COUNT_DEFAULT, PsEstimateError, align_block_size, recommend_ps_num, recommend_weights,
)

TABLE_DIR = re.compile(r"sparse_table(?:_(\d+))?")
KEY_COUNT = re.compile(r"^[ \t]*key_count[ \t]*=[ \t]*([0-9]+)[ \t]*$", re.MULTILINE)
COLD_START_PS_NUM = 12
ARCHIVE_ROOT = "hdfs://jssz-bigdata-proxy-ns1/department/buss_product/flexrec"


def hadoop(*args):
    result = subprocess.run(["hadoop", "fs", *args], capture_output=True, text=True, timeout=120)
    if result.returncode:
        raise ValueError(f"hadoop fs {' '.join(args)} 失败：{result.stderr.strip()[-500:]}")
    return result.stdout


def archived_config(job_url):
    url = urlsplit(job_url)
    match = re.fullmatch(r"/devtrain/distributed/(?:detail/)?([0-9]+)/?", url.path)
    if url.scheme not in ("http", "https") or url.netloc != "beats.bilibili.co" or not match:
        raise ValueError("请提供 BEATS 任务详情链接，或用 --config 指定任务 YAML")
    job_id = match[1]
    pattern = f"{ARCHIVE_ROOT}/????????/{job_id}/config_generated.yaml"
    try:
        listing = hadoop("-ls", pattern)
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        raise ValueError(f"无法查询任务 {job_id} 的归档，请提供本次任务的 YAML 或可读路径。{exc}") from exc
    paths = [line.split(None, 7)[-1] for line in listing.splitlines() if line.startswith("-")]
    if len(paths) != 1:
        raise ValueError(f"任务 {job_id} 匹配到 {len(paths)} 份归档，请用 --config 指定本次任务的 YAML")
    return paths[0]


def table_dirs(ckpt):
    entries = [line.split(None, 7)[-1].rsplit("/", 1)[-1]
               for line in hadoop("-ls", ckpt).splitlines() if line.startswith("d")]
    numbered = []
    for name in entries:
        match = TABLE_DIR.fullmatch(name)
        if match:
            numbered.append((int(match[1] or 0), name))
    numbered.sort()
    if not numbered or [i for i, _ in numbered] != list(range(len(numbered))):
        raise ValueError(f"{ckpt} 下未找到从 0 起连续编号的 sparse_table 目录")
    return [f"{ckpt}/{name}" for _, name in numbered]


def read_table(directory):
    meta_path = directory + "/table.meta"
    meta = json.loads(hadoop("-cat", meta_path))
    sizes = [component["size_bytes"] for component in meta["components"]]
    if any(type(n) is not int or n < 0 for n in sizes) or not sum(sizes):
        raise ValueError(f"{meta_path} 的 components.size_bytes 无效")
    counts = KEY_COUNT.findall(hadoop("-cat", directory + "/sparse_*.meta"))
    if not counts or ("ps_count" in meta and len(counts) != meta["ps_count"]):
        raise ValueError(f"{directory} 的 shard key_count 缺失或数量与 table.meta 不符")
    return {"value_block_size": align_block_size(sum(sizes)), "total_keys": sum(map(int, counts))}


def recommend(args):
    config_path = archived_config(args.job) if args.job else args.config
    if config_path.startswith("hdfs://"):
        content = hadoop("-cat", config_path)
    else:
        content = Path(config_path).read_text()
    config = yaml.safe_load(content)
    if not isinstance(config, dict):
        raise ValueError("请提供本次任务生效的 YAML 配置")

    try:
        ckpt = config["trainer"]["checkpoint"]["path"]["load_path"]
    except (KeyError, TypeError):
        raise ValueError("任务 YAML 中缺少 trainer.checkpoint.path.load_path") from None
    if ckpt is None or (isinstance(ckpt, str) and not ckpt.strip()):
        return {
            "ckpt": None, "ps_num": COLD_START_PS_NUM, "storage_weights": None,
            "message": f"本次为冷启动，默认使用 {COLD_START_PS_NUM} 个 PS pod，表权重沿用任务配置。",
        }
    if not isinstance(ckpt, str):
        raise ValueError("ckpt 路径应为字符串")

    common = config["common"]
    names = [e["meta"]["table_name"] for e in common["embeddings"]]
    if not names or any(not isinstance(n, str) or not n.strip() for n in names):
        raise ValueError("common.embeddings 需要包含有效的表名")
    if len(set(names)) != len(names):
        raise ValueError("配置中的表名重复，无法按表生成建议")
    names.sort()
    slots = args.ps_slot_count
    source = "命令行"
    if slots is None:
        slots = common.get("ps_slot_count", PS_SLOT_COUNT_DEFAULT)
        source = "任务配置" if "ps_slot_count" in common else "FlexRec 默认值"
    if type(slots) is not int or slots < 1:
        raise ValueError("ps_slot_count 需要为正整数")

    ckpt = ckpt.strip().rstrip("/")
    directories = table_dirs(ckpt)
    if len(names) != len(directories):
        raise ValueError("配置的表数与 ckpt 的稀疏表目录数不一致")
    tables = []
    for name, directory in zip(names, directories):
        table = read_table(directory)
        table["name"] = name
        tables.append(table)
    weights = recommend_weights(tables)
    if min(weights.values()) < 1:
        raise ValueError("72 份权重取整后存在非正权重，无法给出有效建议")
    for table in tables:
        table["storage_weight"] = weights[table["name"]]
    ps_num, _ = recommend_ps_num(tables, slots)
    fragment = {"common": {"embeddings": [{"meta": {"table_name": name, "storage_weight": weight}}
                                          for name, weight in weights.items()]}}
    snippet = yaml.safe_dump(fragment, allow_unicode=True, sort_keys=False).rstrip()
    message = (f"根据本次加载的 ckpt，建议下次训练使用 **{ps_num} 个 PS pod**（`ps_num = {ps_num}`），"
               "并同时采用下列各表权重。\n\n"
               "在任务 YAML 的 `common.embeddings` 中按 `table_name` 找到对应的表，"
               "只新增或更新 `meta.storage_weight`，保留其他字段。\n\n"
               f"```yaml\n{snippet}\n```")
    return {"ckpt": ckpt, "ps_num": ps_num, "ps_slot_count": slots, "ps_slot_count_source": source,
            "storage_weights": weights, "message": message}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--job", help="BEATS 任务详情链接，自动查找归档的任务 YAML")
    inputs.add_argument("--config", help="本地或 HDFS 的任务 YAML")
    parser.add_argument("--ps-slot-count", type=int, help="指定目标任务实际使用的 slot 数")
    parser.add_argument("--json", action="store_true", help="输出推荐值和告警正文的 JSON 对象")
    args = parser.parse_args()
    try:
        result = recommend(args)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.TimeoutExpired,
            yaml.YAMLError, PsEstimateError) as exc:
        print(f"无法生成 PS 容量建议：{exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        print(result["message"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
