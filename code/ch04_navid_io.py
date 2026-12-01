"""讲义：第 4 章 视频 VLA 的输入输出：NaVid 怎么只看视频就走
运行：uv run python ch04_navid_io.py
"""
import re

CUR_TOKENS = 64  # 当前帧的指令无关 token
HIS_TOKENS = 4  # 每个历史帧的指令无关 token
QUERY_TOKENS = 1  # 每帧 1 个指令查询 token


def visual_tokens(t, cur=CUR_TOKENS, his=HIS_TOKENS, q=QUERY_TOKENS):
    """第 t 步（t 个历史帧）的视觉 token 数：(q + cur) + t·(q + his)。"""
    return (q + cur) + t * (q + his)


PAT = re.compile(r"(move forward|turn left|turn right|stop)\s*(\d+)?\s*(cm|degree)?", re.I)


def parse(text):
    """文字动作 → VLN-CE 低层动作列表（25 cm 一步、15° 一步）；抠不出来返回 None。"""
    m = PAT.search(text)
    if m is None:
        return None
    kind, num = m.group(1).lower(), int(m.group(2) or 0)
    if kind == "move forward":
        return ["FORWARD"] * round(num / 25)
    if kind.startswith("turn"):
        return ["TURN-" + kind.split()[1].upper()] * round(num / 15)
    return ["STOP"]


def main():
    print("\n第二步 token 数随步数长")
    print("第 0 步：", visual_tokens(0), "；第 20 步：", visual_tokens(20))

    print("\n第三步 文字动作 → 低层动作")
    for s in ["The next action is move forward 75 cm.", "The next action is turn left 30 degrees.", "stop"]:
        print(f"  {s!r} → {parse(s)}")
    print("  'go to the kitchen' →", parse("go to the kitchen"))

    print("\n第四步 训练数据和算力")
    print("专家 320k + 非专家 180k =", 320 + 180, "k 单步样本；24 张 A100 × 28 小时 =", 24 * 28, "GPU 时")


if __name__ == "__main__":
    main()
