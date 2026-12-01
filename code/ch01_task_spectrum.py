"""讲义：第 1 章 导航任务谱系：目标怎么给，任务就叫什么
运行：uv run python ch01_task_spectrum.py
"""
import re

import numpy as np

FORWARD_M = 0.25  # VLN-CE：一次 FORWARD 走 0.25 米
TURN_DEG = 15  # VLN-CE：一次转弯 15°

# NavFoM §3.2 的训练数据（单位：百万条样本）
NAVFOM_NAV = {"VLN": 3.37, "ObjectNav": 1.02, "主动跟踪": 0.897, "自动驾驶": 0.681, "网络视频导航": 2.03}
NAVFOM_QA = {"图像问答": 3.15, "视频问答": 1.61}


def pointnav_update(g, forward_m):
    """PointNav：目标是相对坐标 (前, 左)；直走 forward_m 米后，前方距离减掉走过的，左右不变。"""
    return (g[0] - forward_m, g[1])


def low_level_count(forward_m=0.0, turn_deg=0.0):
    """把一段直走 / 一次转弯换成 VLN-CE 低层动作的次数。"""
    return round(forward_m / FORWARD_M), round(turn_deg / TURN_DEG)


def parse_language_action(text):
    """NaVid 式文字动作 → (动作类型, 数值)；抠不出来返回 None。"""
    m = re.search(r"(move forward|turn left|turn right|stop)\s*(\d+)?", text, re.I)
    if m is None:
        return None
    return m.group(1).lower(), int(m.group(2) or 0)


def main():
    print("\n第 1 步 PointNav 的目标会自己更新")
    print("g = (4, 2)，直走 1 米 →", pointnav_update((4, 2), 1))

    print("\n第 1b 步 低层动作有多碎")
    print("前进 2 米 → FORWARD 次数", low_level_count(forward_m=2)[0])
    print("左转 90° → TURN-LEFT 次数", low_level_count(turn_deg=90)[1])
    kind, num = parse_language_action("The next action is move forward 75 cm.")
    print("NaVid 说 'move forward 75 cm' →", kind, num, "cm =", round(num / 100 / FORWARD_M), "次 FORWARD")

    print("\n第 2 步 NavFoM 的五类导航数据（百万）")
    for k, v in NAVFOM_NAV.items():
        print(f"  {k:<8} {v}")
    nav, qa = sum(NAVFOM_NAV.values()), sum(NAVFOM_QA.values())
    print(f"导航合计 {nav:.2f}（原文写 8.02，分项四舍五入）；问答 {qa:.2f}；总计约 {nav + qa:.1f}（原文 12.7）")

    print("\n第 3 步 训练样本越来越多")
    samples = np.array([0.5, 3.6, 8.02])  # NaVid、Uni-NaVid、NavFoM（导航部分）
    print("NaVid → Uni-NaVid → NavFoM：", samples, "；倍数", np.round(samples[1:] / samples[:-1], 1))


if __name__ == "__main__":
    main()
