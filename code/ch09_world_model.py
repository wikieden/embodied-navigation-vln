"""讲义：第 9 章 导航世界模型：先想象再走
运行：uv run python ch09_world_model.py
"""
import numpy as np

RANKING = {  # 表 2：(ATE, RPE)，越小越好
    "NoMaD 自己出 1 条": (1.93, 0.52),
    "NoMaD 出 16 条，NWM 挑": (1.83, 0.50),
    "NoMaD 出 32 条，NWM 挑": (1.78, 0.48),
    "NWM 自己规划（CEM）": (1.13, 0.35),
}


def imagine_steps(n_cand, horizon, m=1):
    """一次规划要让世界模型想象多少步：候选数 × 每条步数 × 每个候选想象几次。"""
    return n_cand * horizon * m


def toy_imagine(start, actions):
    """玩具"世界模型"：把每步位移 (dx, dy) 累加起来，返回最后的位置（真 NWM 生成的是画面）。"""
    return start + actions[:, :2].sum(0)


def energy(final, goal, actions, max_step=1.0):
    """式 4 的玩具版：−相似度 + 不合法动作的罚分（相似度取负距离）。"""
    sim = -np.linalg.norm(final - goal)
    bad = (np.linalg.norm(actions[:, :2], axis=1) > max_step).sum()
    return -sim + 10.0 * bad


def cem_plan(start, goal, horizon=8, n=120, top=12, iters=1, seed=0):
    rng = np.random.default_rng(seed)
    mu, sigma = np.zeros((horizon, 3)), np.full((horizon, 3), 0.5)   # 每步 [dx, dy, yaw]
    for _ in range(iters):
        cand = mu + sigma * rng.normal(size=(n, horizon, 3))
        e = np.array([energy(toy_imagine(start, a), goal, a) for a in cand])
        elite = cand[np.argsort(e)[:top]]                               # 能量最低的 top 个
        mu, sigma = elite.mean(0), elite.std(0) + 1e-3
    return mu, float(np.linalg.norm(toy_imagine(start, mu) - goal))


def main():
    print("\n第二步 排序用法：候选越多越好（ATE, RPE）")
    for k, v in RANKING.items():
        print(f"  {k}: {v}")

    print("\n第三步 CEM：一次规划想象多少步")
    print("  N = 120 个候选 × 8 步 =", imagine_steps(120, 8), "步（再乘每个候选想象的次数 M）")
    start, goal = np.zeros(2), np.array([4.0, 2.0])
    for it in (1, 3, 5):
        _, err = cem_plan(start, goal, iters=it)
        print(f"  玩具 CEM 迭代 {it} 轮，终点离目标 {err:.3f} 米")


if __name__ == "__main__":
    main()
