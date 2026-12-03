---
name: flexrec-ps-capacity
description: 根据 BEATS 任务链接或 FlexRec 任务 YAML，推荐 PS 台数和各表的 storage_weight。
---

# PS 容量建议

**给 Agent 发什么？** 已有任务，发 BEATS 任务详情链接即可。准备提交新任务，发这次训练的 YAML 文件或可读路径，确认其中的 `trainer.checkpoint.path.load_path` 指向打算加载的 ckpt。

如果只收到 ckpt 路径，提醒用户：“请再发一下这次任务的配置 YAML 或 BEATS 链接，我需要按任务的表名和 slot 数计算。” 等拿到配置再计算。

## 计算推荐值

在 skill 目录运行，任选一个入口：

```bash
python3 scripts/recommend.py --job 'https://beats.bilibili.co/devtrain/distributed/2119249'
python3 scripts/recommend.py --config job.yaml
```

`--job` 按链接里的任务 ID 到 HDFS 查找这次任务归档的 `config_generated.yaml`。如果归档缺失、有多份或无法读取，请用户提供该任务的 YAML 文件或可读路径，再用 `--config`。`--config` 支持本地路径和 `hdfs://` 路径。两个入口都从配置取表名、slot 数和实际加载路径。

运行需要 Python 3 和 PyYAML。查询归档及读取 ckpt 需要 `hadoop fs` 和相应的 HDFS 读权限。

## 把建议发给用户

- **有 ckpt**：一起给出推荐的 PS 台数和按表名列出的权重示例，两者配套使用。
- **配置确认 ckpt 为空**：默认 12 个 PS pod，表权重沿用原配置。
- **字段缺失或读取失败**：说明缺哪份输入，或哪条路径读取失败。

只输出建议。已有告警程序可继续用 `--config job.yaml --json`，读取 `ps_num`、`storage_weights` 和 `message`。

## 训练用户看到的示例

根据本次加载的 ckpt，建议下次训练使用 **5 个 PS pod**（`ps_num = 5`），并同时采用下列各表权重。

在任务 YAML 的 `common.embeddings` 中按 `table_name` 找到对应的表，只新增或更新 `meta.storage_weight`，保留其他字段。

```yaml
common:
  embeddings:
    - meta:
        table_name: mf8sum
        storage_weight: 2
    - meta:
        table_name: mf8sum_mmx64
        storage_weight: 70
```
