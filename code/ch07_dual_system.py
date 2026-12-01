"""讲义：第 7 章 双系统：慢的想、快的走，中间传什么
运行：uv run python ch07_dual_system.py
"""
import numpy as np

F_SLOW, F_FAST, F_CTRL = 2, 30, 200  # DualVLN：System 2、System 1、底层控制器（Hz）

RESULTS = {  # 表 1：R2R-CE val-unseen 的 (SR, SPL)；表 2：VLN-PE val-unseen 的 SR
    "StreamVLN": (56.9, 51.9),
    "DualVLN": (64.3, 58.5),
}


def counts(seconds=1.0, f_slow=F_SLOW, f_fast=F_FAST, f_ctrl=F_CTRL):
    return int(seconds * f_slow), int(seconds * f_fast), int(seconds * f_ctrl)


def reuse(f_slow=F_SLOW, f_fast=F_FAST):
    """同一个潜目标会被快系统用几次。"""
    return f_fast / f_slow


def noisy(x0, eps, u):
    """flow matching 加噪（这里取 α_u = 1 − u、σ_u = u 的直线路径）。"""
    return (1 - u) * x0 + u * eps


def euler_sample(x0, eps, steps=4):
    """用真速度 ε − x0 从纯噪声往回走，验证能回到 x0。"""
    x = eps.copy()
    for _ in range(steps):
        x = x - (1.0 / steps) * (eps - x0)
    return x


def main():
    print("\n第一步 三层频率：1 秒里各跑几次")
    print("System 2 / System 1 / 控制器：", counts())
    print("0.5 米/秒时，大脑两次思考之间走了", 0.5 / F_SLOW, "米")

    print("\n第三步 异步：同一个潜目标被快系统用几次")
    print(reuse(), "次")
    rng = np.random.default_rng(0)
    x0 = np.stack([np.linspace(0, 3, 32), np.zeros(32)], axis=1)  # 32 个航点，一条 3 米直线
    eps = rng.normal(size=x0.shape)
    print("u = 0.5 时第 1 个航点：", np.round(noisy(x0, eps, 0.5)[0], 3), "；速度目标 = ε − x0")
    print("用真速度走 4 步回到真值：", np.allclose(euler_sample(x0, eps), x0))

    print("\n第四步 结果（R2R-CE val-unseen：SR, SPL）")
    for k, v in RESULTS.items():
        print(f"  {k}: {v}")
    print("SR 差", round(RESULTS["DualVLN"][0] - RESULTS["StreamVLN"][0], 1), "个点")


if __name__ == "__main__":
    main()
