"""讲义：第 3 章 评测指标：SR、SPL、OSR、nDTW 各罚什么
运行：uv run python ch03_metrics.py
"""
import numpy as np

D_TH = 3.0  # 成功阈值 3 米

# 讲义的三个编的回合：最短路长、实际走了、停下时离目标、途中离目标最近
EPISODES = {"甲": (10, 12, 1, 1), "乙": (8, 20, 2, 2), "丙": (10, 15, 6, 1)}


def metrics(episodes, d_th=D_TH):
    sl, tl, final, closest = (np.array(c, dtype=float) for c in zip(*episodes.values()))
    s = (final <= d_th).astype(float)
    return {
        "SR": s.mean(),
        "NE": final.mean(),
        "TL": tl.mean(),
        "SPL": (s * sl / np.maximum(tl, sl)).mean(),
        "OSR": (closest <= d_th).mean(),
    }


def dtw(r, q):
    """动态规划：D[i][j] = d(r_i, q_j) + min(左, 上, 左上)。"""
    r, q = np.asarray(r, float), np.asarray(q, float)
    n, m = len(r), len(q)
    D = np.full((n + 1, m + 1), np.inf)
    D[0, 0] = 0.0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost = np.linalg.norm(r[i - 1] - q[j - 1])
            D[i, j] = cost + min(D[i - 1, j], D[i, j - 1], D[i - 1, j - 1])
    return D[n, m]


def ndtw(r, q, d_th=D_TH):
    return float(np.exp(-dtw(r, q) / (len(r) * d_th)))


def main():
    print("\n第一步 SR 和 NE；第二步 SPL 和 TL；第三步 OSR")
    for k, v in metrics(EPISODES).items():
        print(f"  {k} = {v:.3f}")

    print("\n第四步 nDTW")
    R = [(0, 0), (1, 0), (2, 0)]
    Q = [(0, 0), (1, 1), (2, 0)]
    print("DTW =", dtw(R, Q), "；nDTW =", round(ndtw(R, Q), 3))
    print("走得和参考一模一样：nDTW =", ndtw(R, R))


if __name__ == "__main__":
    main()
