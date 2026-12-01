"""讲义：第 8 章 跨本体：一个模型怎么跑四足、无人机和车
运行：uv run python ch08_cross_embodiment.py
"""
import numpy as np

# 附录表 7：每个本体每一维的缩放系数（训练数据的第 99 百分位）；None 表示这个本体没有这一维
ALPHA = {
    "indoor": {"x": 1.0, "y": 0.433, "z": None, "theta": 2.09},
    "uav": {"x": 7.93, "y": 3.19, "z": 7.85, "theta": 1.04},
    "car": {"x": 50.8, "y": 14.9, "z": None, "theta": 1.52},
}

ABLATION = {  # 表 6，VLN-CE RxR val-unseen：(SR, SPL)
    "视角-历史 PE 直接加到视觉 token": (52.3, 46.3),
    "每个视角单独学一个特殊 token": (59.1, 52.0),
    "手工 token（不加角度、时间）": (53.6, 46.1),
    "TVI token": (64.4, 56.2),
}


def unit_circle(deg):
    """方位角 → 单位圆上的点 (cos φ, sin φ)。"""
    r = np.deg2rad(deg)
    return np.array([np.cos(r), np.sin(r)])


def angle_gap(a_deg, b_deg):
    """两个方向：直接相减的差，和单位圆上的欧氏距离。"""
    return abs(a_deg - b_deg), float(np.linalg.norm(unit_circle(a_deg) - unit_circle(b_deg)))


def sincos_pe(x, dim=8):
    """标准正弦位置编码（NumPy 版，维度是编的）。"""
    freqs = np.exp(np.arange(0, dim, 2) * (-np.log(1e4) / dim))
    return np.concatenate([np.sin(x * freqs), np.cos(x * freqs)])


def angle_pe(deg, dim=8):
    """AnglePE：先取 cos、sin，再各自做正弦编码拼起来。"""
    c, s = unit_circle(deg)
    return np.concatenate([sincos_pe(c, dim), sincos_pe(s, dim)])


def to_meters(norm, body, dim="x"):
    """把网络输出的归一化值（[-1, 1]）按本体缩放成真实单位。"""
    a = ALPHA[body][dim]
    if a is None:
        raise ValueError(f"{body} 没有 {dim} 这一维")
    return norm * a


def main():
    print("\n第二步 角度为什么先取 cos、sin")
    for a, b in [(350, 10), (10, 170)]:
        raw, d = angle_gap(a, b)
        print(f"  {a}° 和 {b}°：直接相减 {raw}，单位圆上距离 {d:.3f}")
    print("  0° 和 360° 的 AnglePE 一样吗：", np.allclose(angle_pe(0), angle_pe(360)))
    print("  消融（SR, SPL）：")
    for k, v in ABLATION.items():
        print(f"    {k}: {v}")

    print("\n第三步 同一个归一化输出 x = 0.5，换本体")
    for body in ALPHA:
        print(f"  {body}: {to_meters(0.5, body):.3f} 米")
    print("  汽车 / 室内 =", ALPHA["car"]["x"] / ALPHA["indoor"]["x"], "倍")


if __name__ == "__main__":
    main()
