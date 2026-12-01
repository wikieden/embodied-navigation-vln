"""讲义：第 11 章 仿真到真机：掉点在哪、怎么诊断
运行：uv run python ch11_sim2real.py
"""
REAL = {  # 综述 2607.09792 的真机测试（%）：仿真 SR 和真机 SR、OSR、SSR、CR
    "单体 JanusVLN": {"sim_sr": 61, "sr": 22, "osr": 27, "ssr": 17, "cr": 51},
    "分层 CLASH": {"sim_sr": 66, "sr": 51, "osr": 67, "ssr": 37, "cr": 7},
}


def gaps(m):
    """几个诊断信号：仿真到真机掉了多少、OSR − SR（会走不会停）、SR − SSR（停了不对）、CR。"""
    return {
        "drop": m["sim_sr"] - m["sr"],
        "osr_sr": m["osr"] - m["sr"],
        "sr_ssr": m["sr"] - m["ssr"],
        "cr": m["cr"],
    }


def main():
    print("\n第一步、第三步 两个模型的诊断信号")
    for name, m in REAL.items():
        print(f"  {name}: {gaps(m)}")
    print("  读法见讲义第三步：先看 OSR 判断走不走得到，再看两个差和 CR")


if __name__ == "__main__":
    main()
