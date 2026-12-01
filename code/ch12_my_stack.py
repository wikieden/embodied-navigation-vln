"""讲义：第 12 章 我做的具身大脑与 TempoMem，以及可以直接用的后训练模型
运行：uv run python ch12_my_stack.py（需要 tempomem：uv sync 会从 GitHub 装）
"""
import tempfile
from pathlib import Path

import numpy as np
from tempomem import Detection, TempoMem

DIM = 16  # 演示用的特征维度（真实场景用 OpenCLIP 的 512）


def feat(seed):
    return np.random.default_rng(seed).normal(size=DIM).astype(np.float32)


def box(label, c, half, f, ts):
    c = np.asarray(c, float)
    return Detection(label, f, center_xyz=tuple(c), bbox_min=tuple(c - half), bbox_max=tuple(c + half), ts=ts)


def fusion_demo(path):
    """同一个杯子看到两次 + 一把椅子：commit 后节点数、杯子中心。"""
    mug = feat(1)
    with TempoMem.open(path, embedding_dim=DIM) as mem:
        mem.add_detections([
            box("mug", (1.20, 0.30, 0.90), 0.05, mug, 1.0),
            box("mug", (1.21, 0.31, 0.90), 0.05, mug, 2.0),
            box("chair", (3.0, 1.0, 0.45), 0.3, feat(2), 3.0),
        ])
        st = mem.commit()
        hit = [h for h in mem.spatial(near=(1.0, 0.0, 1.0), radius=2.0) if h.label == "mug"][0]
        return st.nodes_after, tuple(round(float(v), 3) for v in hit.center_xyz)


def relation_demo(path):
    """桌子、桌上的杯子、旁边的椅子：relate() 的关系条数、"桌上有什么"、序列化文字。"""
    with TempoMem.open(path, embedding_dim=DIM) as mem:
        mem.add_detections([
            Detection("table", feat(3), center_xyz=(2.0, 2.0, 0.40), bbox_min=(1.5, 1.6, 0.0), bbox_max=(2.5, 2.4, 0.80), ts=1.0),
            Detection("mug", feat(4), center_xyz=(2.0, 2.0, 0.85), bbox_min=(1.95, 1.95, 0.80), bbox_max=(2.05, 2.05, 0.90), ts=2.0),
            Detection("chair", feat(5), center_xyz=(2.8, 2.0, 0.45), bbox_min=(2.6, 1.8, 0.0), bbox_max=(3.0, 2.2, 0.90), ts=3.0),
        ])
        mem.commit()
        n_rel = mem.relate()
        res = mem.query("what's on the table")
        return n_rel, [h.label for h in res.nodes], mem.serialize(format="prompt")


def decay_factor(age_days, half_life_days=30.0):
    """TempoMem decay() 的衰减系数：0.5 ** (Δt / T½)。"""
    return 0.5 ** (age_days / half_life_days)


def main():
    d = Path(tempfile.mkdtemp())  # 演示用的临时目录，.smem 文件写在这里
    print("\n第二步 融合：三条观测 → 几个节点")
    n, center = fusion_demo(d / "kitchen.smem")
    print("  节点数", n, "；杯子中心", center)

    print("\n第二步 关系和查询")
    n_rel, labels, text = relation_demo(d / "table.smem")
    print("  relate() 算出", n_rel, "条关系；query('what's on the table') →", labels)
    print(text)

    print("\n附录 衰减：30 天半衰期，看不见 30 天后置信度乘", decay_factor(30))

if __name__ == "__main__":
    main()
