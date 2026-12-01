"""讲义：第 10 章 长期空间记忆：LingBot-Map 建图，LingBot-Navi 记住场景
运行：uv run python ch10_spatial_memory.py
"""
import numpy as np

M_TOKENS = 500    # 一帧的图像 token 数（约 500）
EXTRA = 6         # 相机、锚点、寄存器 token：轨迹记忆里每帧只留这 6 个
VOXEL = 0.32      # LingBot-Navi 的体素边长（米）
GRID, KEEP = 0.25, 0.02   # 记忆块选择：0.25 米平面格子，新覆盖超过档案面积 2% 才留

MEMORY_ABLATION = {  # 表 5a，GOAT-Bench 子集：(子任务 SR, SPL)
    "只留最近约 5 米": (61.73, 31.32),
    "跨请求保留记忆": (68.60, 38.04),
    "预先建好的完整记忆": (75.04, 44.67),
}


def gca_context(n, k, T, M=M_TOKENS):
    """GCA：锚点 n 帧 + 窗口 k 帧留全部 token，所有帧再各留 6 个（原文的近似写法）。"""
    return (n + k) * M + EXTRA * T


def causal_context(T, M=M_TOKENS):
    """普通因果注意力：每帧全部 token 都留着。"""
    return T * (M + EXTRA)


def voxelize(points, feats, voxel=VOXEL):
    """一个体素一个 token（特征取平均是简化写法）。"""
    keys = np.floor(points / voxel).astype(np.int64)
    uniq, inv = np.unique(keys, axis=0, return_inverse=True)
    inv = inv.ravel()
    tok = np.zeros((len(uniq), feats.shape[1]))
    np.add.at(tok, inv, feats)
    tok /= np.bincount(inv)[:, None]
    return (uniq + 0.5) * voxel, tok


def select_blocks(blocks, grid=GRID, keep=KEEP):
    """从新到旧看记忆块（每块是一组 (x, y) 点），新覆盖的格子超过档案总格子数的 keep 才留。"""
    cells = [set(map(tuple, np.floor(b / grid).astype(int))) for b in blocks]
    total = len(set().union(*cells))
    covered, kept = set(), []
    for i in reversed(range(len(blocks))):          # 最新的在最后
        new = cells[i] - covered
        if len(new) > keep * total:
            kept.append(i)
            covered |= cells[i]
    return sorted(kept)


def room_scan(rng, x0, x1, n=4000):
    """玩具：在一个房间的地面上撒点（模拟一段视频重建出的表面点）。"""
    return np.column_stack([rng.uniform(x0, x1, n), rng.uniform(0, 3, n), np.zeros(n)])


def main():
    print("\n第二步 LingBot-Map 的上下文（n = 3、k = 16、T = 10,000）")
    g, c = gca_context(3, 16, 10_000), causal_context(10_000)
    print(f"  GCA {g:,} token；因果注意力 {c:,} token；每多一帧：{M_TOKENS + EXTRA} vs {EXTRA}")

    print("\n第三步 一个体素一个 token：同一个房间看三遍")
    rng = np.random.default_rng(0)
    frames, mem = [], None
    for trip in range(3):
        pts = room_scan(rng, 0, 4)
        frames.append(pts)
        allp = np.concatenate(frames)
        mem, _ = voxelize(allp, rng.normal(size=(len(allp), 4)))
        print(f"  第 {trip + 1} 趟：原始点 {len(allp):,}，体素 token {len(mem)}")
    blocks = [room_scan(rng, 0, 4, 800)[:, :2], room_scan(rng, 4, 8, 800)[:, :2], room_scan(rng, 0, 4, 800)[:, :2]]
    print("  三个记忆块（A 房、B 房、又回 A 房），留下：", select_blocks(blocks), "（A 房只留最新那次）")

    print("\n第四步 记忆帮了多少（SR, SPL）")
    for k, v in MEMORY_ABLATION.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
