"""讲义：第 6 章 动作接口之争：离散动作 / 语言化中层动作 / 像素目标 / 连续轨迹
运行：uv run python ch06_action_interface.py
"""
import math
import re

V_FWD = 0.5  # NaVILA：前进速度 0.5 米/秒
W_TURN = math.pi / 6  # NaVILA：转弯角速度 π/6 弧度/秒 = 30°/秒


def navila_velocity(text):
    """中层动作 → (线速度 m/s, 角速度 rad/s, 执行秒数)。"""
    m = re.search(r"(move forward|turn left|turn right|stop)\s*(\d+)?", text, re.I)
    kind, num = m.group(1).lower(), int(m.group(2) or 0)
    if kind == "move forward":
        return V_FWD, 0.0, num / 100 / V_FWD
    if kind == "turn left":
        return 0.0, W_TURN, math.radians(num) / W_TURN
    if kind == "turn right":
        return 0.0, -W_TURN, math.radians(num) / W_TURN
    return 0.0, 0.0, 0.0


def merge_actions(steps, max_merge=3):
    """NaVILA 造数据：连续的同类低层动作合并，最多 3 个。steps 里 F = 前进 25 cm，L/R = 转 15°。"""
    out, i = [], 0
    while i < len(steps):
        j = i
        while j < len(steps) and steps[j] == steps[i] and j - i < max_merge:
            j += 1
        n = j - i
        if steps[i] == "F":
            out.append(f"move forward {25 * n} cm")
        else:
            out.append(f"turn {'left' if steps[i] == 'L' else 'right'} {15 * n} degrees")
        i = j
    return out


def pixel_to_ground(v, h=1.0, f=300.0, cy=240.0):
    """水平针孔相机：第 v 行像素对应的地面距离 d = h·f / (v − cy)。"""
    return h * f / (v - cy)


def main():
    print("\n第一步 Uni-NaVid 一次说 4 个动作：前进 25 cm、转 30°")
    print(["FORWARD", "FORWARD", "TURN-LEFT", "FORWARD"])

    print("\n第二步 NaVILA 中层动作 → 速度和时长")
    for s in ["move forward 75 cm", "turn left 30 degrees", "stop"]:
        v, w, sec = navila_velocity(s)
        print(f"  {s!r}: v = {v} m/s, ω = {w:.3f} rad/s, 执行 {sec:.1f} 秒")
    print("  造数据时合并：", merge_actions(list("FFFFLL")))

    print("\n第三步 像素目标 → 地面距离")
    print("h = 1.0 m、f = 300、cy = 240，第 340 行 →", pixel_to_ground(340), "米")

    print("\n第四步 NavFoM 轨迹头：8 个航点，损失 = 10 × MSE + 问答损失")
    pred = [(0.1 * i, 0.0, 0.0) for i in range(1, 9)]
    gt = [(0.1 * i, 0.02, 0.0) for i in range(1, 9)]
    mse = sum((a - b) ** 2 for p, g in zip(pred, gt) for a, b in zip(p, g)) / 24
    print(f"每个 y 偏 0.02 的 MSE = {mse:.6f}，× β = 10 → {10 * mse:.5f}")


if __name__ == "__main__":
    main()
