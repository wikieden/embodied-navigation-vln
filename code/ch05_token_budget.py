"""讲义：第 5 章 长视频 token 预算：合并、池化、按预算采样
运行：uv run python ch05_token_budget.py
"""
import math

import numpy as np

NX = 256  # EVA-CLIP 每帧 256 个 token
ALPHA = {"curr": 2, "short": 8, "long": 16}  # Uni-NaVid 三级池化倍数
B_SHORT = 64  # 短期队列长度
TAU = 0.95  # 长期合并阈值
EPS = 0.1  # BATS 保底概率


def per_frame(alpha):
    """网格池化后每帧剩几个 token：256 / α²。"""
    return NX // alpha**2


def uninavid_tokens(frames, b_short=B_SHORT, tau=TAU):
    """按 Uni-NaVid 算法 1 处理一串帧特征（每帧一个向量代表），返回走到最后一帧时的 token 数和长期队列长度。"""
    short, long_, k = [], [], 0
    for t in range(1, len(frames)):
        short.append(frames[t - 1])  # 上一帧当前 → 进短期
        if len(short) > b_short:
            x = short.pop(0)  # 最老的短期帧 → 准备进长期
            if long_ and np.dot(long_[-1], x) / (np.linalg.norm(long_[-1]) * np.linalg.norm(x)) > tau:
                long_[-1] = (k * long_[-1] + x) / (k + 1)  # 式 5：和最后一个长期 token 求平均
                k += 1
            else:
                long_.append(x)
                k = 1
    n = per_frame(ALPHA["curr"]) + per_frame(ALPHA["short"]) * len(short) + per_frame(ALPHA["long"]) * len(long_)
    return n, len(long_)


def toy_frames(places, per_place, tail, dim=16, noise=0.03, seed=0):
    """编的帧序列：先在 places 个地方各待 per_place 帧，再走 tail 帧一直换地方。"""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(places):
        c = rng.normal(size=dim)
        out += [c + noise * rng.normal(size=dim) for _ in range(per_place)]
    out += [rng.normal(size=dim) for _ in range(tail)]
    return out


def bats_e_max(n_cam, budget):
    """预算约束 ((4+1)E + (64+1))·N ≤ B  →  E ≤ (B − 65N) / (5N)。"""
    return (budget - 65 * n_cam) / (5 * n_cam)


def bats_expected(k, T, eps=EPS):
    return (1 - eps) * (1 - math.exp(-k)) / k * T + eps * T


def bats_k(T, e_max, eps=EPS):
    """二分法解出 k，让期望帧数等于 e_max（原文用 Brent 法）。"""
    lo, hi = 1e-6, 200.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if bats_expected(mid, T, eps) > e_max:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def bats_prob(t, T, k, eps=EPS):
    return (1 - eps) * math.exp(k * (t - T) / T) + eps


ABLATION = {  # NavFoM 表 6，RxR val-unseen：(SR, SPL, nDTW)
    "1024 均匀采样": (59.7, 49.6, 57.9),
    "1024 BATS": (62.5, 53.9, 64.1),
    "2048 均匀采样": (62.4, 54.0, 63.9),
    "2048 Token 合并": (63.2, 54.9, 64.4),
    "2048 BATS": (64.4, 56.2, 65.8),
}


def main():
    print("\n第一步 全存：每帧 256 个 token")
    print("10 帧：", NX * 10, "；100 帧：", NX * 100)

    print("\n第二步 Uni-NaVid 三级记忆")
    print("每帧 token：当前", per_frame(2), "、短期", per_frame(8), "、长期", per_frame(16))
    frames = toy_frames(places=7, per_place=5, tail=65)  # 前 35 帧在 7 个地方各待 5 帧
    n, m = uninavid_tokens(frames)
    print(f"走到第 {len(frames)} 帧：长期 token {m} 个，总 token {n}（全存 {NX * len(frames)}）")
    print("当前 + 短期的上限：", per_frame(2) + per_frame(8) * B_SHORT)

    print("\n第三步 NavFoM BATS")
    for n_cam in (1, 4):
        print(f"{n_cam} 路相机、预算 2048：最多留 {bats_e_max(n_cam, 2048):.1f} 帧")
    T, e_max = 200, bats_e_max(4, 2048)
    k = bats_k(T, e_max)
    print(f"4 路、T = {T}：k = {k:.3f}；P(最早) = {bats_prob(1, T, k):.3f}，P(第 100 帧) = {bats_prob(100, T, k):.3f}，"
          f"P(倒数第 10) = {bats_prob(190, T, k):.3f}，P(最新) = {bats_prob(T, T, k):.3f}")

    print("\n第四步 NavFoM 消融（SR, SPL, nDTW）")
    for name, v in ABLATION.items():
        print(f"  {name:<14} {v}")


if __name__ == "__main__":
    main()
