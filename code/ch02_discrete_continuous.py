"""讲义：第 2 章 离散 vs 连续：选节点 vs 真走
运行：uv run python ch02_discrete_continuous.py
"""
import math

FORWARD_M = 0.25
TURN_DEG = 15


def next_viewpoints(here, heading_deg, positions, edges, fov_deg=90):
    """R2R 式 1：下一步能去的站点 = 原地 ∪ {有边、并且在视野里的相邻站点}。"""
    out = [here]
    for a, b in edges:
        other = b if a == here else a if b == here else None
        if other is None:
            continue
        dx, dy = positions[other][0] - positions[here][0], positions[other][1] - positions[here][1]
        ang = math.degrees(math.atan2(dy, dx)) - heading_deg
        ang = (ang + 180) % 360 - 180  # 换到 [-180, 180)
        if abs(ang) <= fov_deg / 2:
            out.append(other)
    return out


def route_actions(segments):
    """segments：[("F", 米) 或 ("L"/"R", 度)]，最后自动加一个 STOP。返回各动作次数。"""
    count = {"FORWARD": 0, "TURN-LEFT": 0, "TURN-RIGHT": 0, "STOP": 1}
    for kind, v in segments:
        if kind == "F":
            count["FORWARD"] += round(v / FORWARD_M)
        else:
            count["TURN-LEFT" if kind == "L" else "TURN-RIGHT"] += round(v / TURN_DEG)
    return count


def main():
    print("\n第一步 离散：能去的站点 W_{t+1}")
    pos = {"P": (0, 0), "Q": (1, -1), "R": (-2, 0), "S": (1, 1)}  # 朝 +x 看；Q 右前、R 身后、S 左前
    edges = [("P", "Q"), ("P", "R")]  # S 和 P 之间隔着墙，没有边
    print("站在 P、朝 +x：", next_viewpoints("P", 0, pos, edges))
    print("R2R 每张图平均 117 个站点、平均度数 4.1、站点相距 2.25 米；路径 4–6 条边、平均 10 米")

    print("\n第三步 连续：同一条 10 米的路要几步")
    c = route_actions([("F", 6), ("L", 90), ("F", 4)])
    print(c, "合计", sum(c.values()), "步")
    print("离散设定大约跳", round(10 / 2.25, 1), "站")
    print("VLN-CE：平均 55.88 步；R2R 路径迁移成功 77%，共 4475 条")


if __name__ == "__main__":
    main()
