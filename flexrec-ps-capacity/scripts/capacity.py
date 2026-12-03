"""按稀疏表的内存需求分配每台 PS 的 72 GiB，再计算容纳当前 key 数 1.5 倍所需的台数。"""
import math

RESERVE_RATIO = 0.5
WEIGHT_TOTAL = 72                        # 推荐权重之和，权重即每台 PS 给该表的 GB 数
PS_SLOT_COUNT_DEFAULT = 731              # common/config_parser.cpp 的默认值
PS_MEMORY_BYTES = int(80 * (1 << 30) * 0.9)
INDEX_BLOCK_SIZE = 17                    # sizeof(std::pair<uint64_t, ValueMeta>) + 1


class PsEstimateError(RuntimeError):
    """无法根据 checkpoint 得到有效的容量建议。"""


def align_block_size(size: int) -> int:
    return (size + 7) & ~7


def key_capacity(memory: int, value_block_size: int) -> int:
    """一个 slot 在 memory 字节内最多能存多少 key（CalculateOptimalReserve）。"""
    best = 0
    for n in range(40):
        buckets = 1 << n
        hashmap_memory = buckets * INDEX_BLOCK_SIZE
        if hashmap_memory >= memory:
            break
        best = max(best, min((memory - hashmap_memory) // value_block_size, buckets * 7 // 8))
    return best


def slot_capacity(memory_ratio: float, slots_per_ps: int, value_block_size: int) -> int:
    """一台 PS 加载 slots_per_ps 个 slot 时，该表每个 slot 的容量。"""
    # 本台给该表的内存 = 单机总量 × 权重占比，再平分给本台的每个 slot（向上取整），
    # 最后算这么多内存能存多少 key。例：72GiB × 5/71 ÷ 92 个 slot ≈ 56.4MB → 195,432 个 key
    return key_capacity(math.ceil(PS_MEMORY_BYTES * memory_ratio / slots_per_ps), value_block_size)


def min_ps_for_table(total_keys: int, value_block_size: int, memory_ratio: float,
                     slot_count: int) -> int:
    """单张表装得下 total_keys × (1 + RESERVE_RATIO) 的最小 PS 数。"""
    required = math.ceil(total_keys * (1 + RESERVE_RATIO))
    for ps_num in range(1, slot_count + 1):
        slots_per_ps = math.ceil(slot_count / ps_num)
        if slot_count * slot_capacity(memory_ratio, slots_per_ps, value_block_size) >= required:
            return ps_num
    raise PsEstimateError(f'{total_keys} 个 key 在 {slot_count} 个 PS 下也装不下')


def recommend_ps_num(tables, slot_count: int) -> tuple:
    """tables：[{name, total_keys, value_block_size, storage_weight}]。返回 (ps_num, 瓶颈表名)。"""
    total_weight = sum(t['storage_weight'] for t in tables)
    best = (0, '')
    for t in tables:
        need = min_ps_for_table(t['total_keys'], t['value_block_size'],
                                t['storage_weight'] / total_weight, slot_count)
        if need > best[0]:
            best = (need, t['name'])
    return best


def recommend_weights(tables) -> dict:
    """把每台 PS 的 72 GiB 按各表需存的数据量分配，取整差额由最大权重表承担。"""
    need = {t['name']: t['total_keys'] * (t['value_block_size'] + INDEX_BLOCK_SIZE * 8 / 7)
            for t in tables}                                    # 每表需存多少字节（value + 目录）
    total = sum(need.values())
    if not total:
        raise PsEstimateError('ckpt 里所有表都没有 key')
    # ①② 每表应得 72 × 占比 GB，四舍五入；max(1, …) 把 0 份兜成 1 份
    weights = {name: max(1, round(WEIGHT_TOTAL * n / total)) for name, n in need.items()}
    # ③ 取整和补 1 让总和偏离 72，偏多少就让最大的表少拿（或多拿）多少
    largest = max(weights, key=weights.get)
    weights[largest] += WEIGHT_TOTAL - sum(weights.values())
    return weights
