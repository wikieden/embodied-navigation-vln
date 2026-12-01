# 具身导航 · VLN

**在线阅读：<https://wikieden.github.io/embodied-navigation-vln/>** · [讲义目录](https://wikieden.github.io/embodied-navigation-vln/lessons/index.html) · [全部动画](https://wikieden.github.io/embodied-navigation-vln/animations/index.html) · [复习卡片](https://wikieden.github.io/embodied-navigation-vln/review.html) · [全部讲义书](https://wikieden.github.io/ai-books/)

> 在线阅读：<https://wikieden.github.io/embodied-navigation-vln/>
> 12 章 · 13 个动画（GIF + 可交互页面）· 24 张复习卡片 · 覆盖 R2R / VLN-CE 到 NaVid、Uni-NaVid、NavFoM、NaVILA、DualVLN、NWM、LingBot-Map / LingBot-Navi，以及 2026 年的真机评测综述

## 这本书讲什么

从"导航任务怎么定义、怎么打分"讲起，经过视频 VLA（只看视频就出动作）、长视频的 token 预算、动作接口、双系统、跨本体、世界模型，一直走到长期空间记忆和上真机。最后一章讲我自己做的具身大脑 Chronotope 和空间记忆层 TempoMem，以及今天能直接下载来用的后训练模型。

- **适合谁**：知道 Transformer 和 VLM 是什么；策略、行为克隆、双系统的基础见 [vla-deep-dive 讲义](https://wikieden.github.io/vla-from-scratch/lessons/index.html)，世界模型的基础见 [《世界模型与 WAM 流派》](https://wikieden.github.io/world-models-wam/lessons/index.html)；
- **读完能做什么**：读懂 2025–2026 年导航论文的表格（SR、SPL、OSR、SSR 各罚什么），说清楚一个导航模型的输入、记忆、动作接口和部署结构，拿到真机失败的模型知道先查哪一环，知道去哪下载权重、怎么接进自己的系统；
- **怎么读**：按章顺序读。每章先看讲解和动画，再自己做练习，最后用复习卡片隔几天考自己。

## 讲解的特点

- **一次一小步**：每个概念按"白话类比 → 公式（每个符号说清楚怎么读）→ 小数字亲手算一遍 → 一句话"讲。
- **关键机制都有图和动画**：token 怎么随帧数长、BATS 留哪些帧、像素目标怎么换成距离、双系统的时间轴、CEM 怎么收紧、体素记忆为什么不涨，都配了静态图（`notes/figures/`）和可以拖动的交互动画。
- **对照原文**：讲到论文的地方标本地文本行号（如 L1515–L1522），没读全文、只看过摘要的工作明确标"摘要级"。
- **保留真实的学习过程**：练习与作答记录里是学习时的原话、对错和点评。
- **术语不设门槛**：缩写第一次出现就给英文全称并逐词解释，全书缩写见 [缩写与术语表](https://wikieden.github.io/embodied-navigation-vln/lessons/appendix-glossary.html)。
- **每章都有代码对照**：`solutions/chapter-code/` 每章一个模块 + notebook，配测试核对和讲义一致；第 12 章调用真实的 TempoMem。只算讲过的例子，不提前给练习答案。
- **每章收尾有口诀**：全部口诀汇总在本页末尾。

## 示例动画

<table>
<tr>
<td width="33%" valign="top"><img src="https://wikieden.github.io/embodied-navigation-vln/animations/05-token-budget.gif" width="100%" alt="第 5 章 · 长视频 token 预算"><br><b>第 5 章 · 长视频 token 预算</b><br>全存、三级合并、按预算采样：token 怎么随帧数长<br><a href="https://wikieden.github.io/embodied-navigation-vln/lessons/05-token-budget.html">讲义</a> · <a href="https://wikieden.github.io/embodied-navigation-vln/animations/05-token-budget.html">▶ 交互</a></td>
<td width="33%" valign="top"><img src="https://wikieden.github.io/embodied-navigation-vln/animations/07-dual-system.gif" width="100%" alt="第 7 章 · 双系统"><br><b>第 7 章 · 双系统</b><br>慢系统 2 Hz 定目标，快系统 30 Hz 边走边绕障<br><a href="https://wikieden.github.io/embodied-navigation-vln/lessons/07-dual-system.html">讲义</a> · <a href="https://wikieden.github.io/embodied-navigation-vln/animations/07-dual-system.html">▶ 交互</a></td>
<td width="33%" valign="top"><img src="https://wikieden.github.io/embodied-navigation-vln/animations/09-world-model.gif" width="100%" alt="第 9 章 · 导航世界模型"><br><b>第 9 章 · 导航世界模型</b><br>CEM 撒 120 条候选，一轮轮收紧到目标<br><a href="https://wikieden.github.io/embodied-navigation-vln/lessons/09-world-model.html">讲义</a> · <a href="https://wikieden.github.io/embodied-navigation-vln/animations/09-world-model.html">▶ 交互</a></td>
</tr>
<tr>
<td width="33%" valign="top"><img src="https://wikieden.github.io/embodied-navigation-vln/animations/10-spatial-memory.gif" width="100%" alt="第 10 章 · 长期空间记忆"><br><b>第 10 章 · 长期空间记忆</b><br>来回走三趟：帧档案涨三倍，体素记忆不涨<br><a href="https://wikieden.github.io/embodied-navigation-vln/lessons/10-spatial-memory.html">讲义</a> · <a href="https://wikieden.github.io/embodied-navigation-vln/animations/10-spatial-memory.html">▶ 交互</a></td>
<td width="33%" valign="top"><img src="https://wikieden.github.io/embodied-navigation-vln/animations/11-sim2real.gif" width="100%" alt="第 11 章 · 仿真到真机"><br><b>第 11 章 · 仿真到真机</b><br>拖动四环能力，看 OSR / SR / SSR / CR 怎么分开<br><a href="https://wikieden.github.io/embodied-navigation-vln/lessons/11-sim2real.html">讲义</a> · <a href="https://wikieden.github.io/embodied-navigation-vln/animations/11-sim2real.html">▶ 交互</a></td>
<td width="33%" valign="top"><img src="https://wikieden.github.io/embodied-navigation-vln/animations/12-my-stack.gif" width="100%" alt="第 12 章 · TempoMem"><br><b>第 12 章 · TempoMem</b><br>观测 → 融合 → 关系 → 查询 → 交给 LLM<br><a href="https://wikieden.github.io/embodied-navigation-vln/lessons/12-my-stack.html">讲义</a> · <a href="https://wikieden.github.io/embodied-navigation-vln/animations/12-my-stack.html">▶ 交互</a></td>
</tr>
</table>

全部动画见 [动画目录](https://wikieden.github.io/embodied-navigation-vln/animations/index.html)。

## 目录

| 章 | 主题 | 一句话精要 | 动画 | 卡片 | 状态 |
|---|---|---|---|---|---|
| [1](https://wikieden.github.io/embodied-navigation-vln/lessons/01-task-spectrum.html) | 导航任务谱系：目标怎么给，任务就叫什么 | PointNav / ObjectNav / ImageNav / VLN 只差目标的给法；2026 年都往一个模型里收 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/01-task-spectrum.html">▶</a> <a href="https://wikieden.github.io/embodied-navigation-vln/animations/01b-vln-episode.html">▶</a> | N01–N02 | 正文完成，练习待作答 |
| [2](https://wikieden.github.io/embodied-navigation-vln/lessons/02-discrete-continuous.html) | 离散 vs 连续：选节点 vs 真走 | R2R 送了导航图、瞬移司机和报站；VLN-CE 一步 0.25 米，平均 55.88 步 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/02-discrete-continuous.html">▶</a> | N03–N04 | 正文完成，练习待作答 |
| [3](https://wikieden.github.io/embodied-navigation-vln/lessons/03-metrics.html) | 评测指标：SR、SPL、OSR、nDTW 各罚什么 | SR 看落点，SPL 扣绕远，OSR − SR 是"不会停"，nDTW 比路线 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/03-metrics.html">▶</a> | N05–N06 | 正文完成，练习待作答 |
| [4](https://wikieden.github.io/embodied-navigation-vln/lessons/04-navid-io.html) | 视频 VLA 的输入输出：NaVid 怎么只看视频就走 | 当前帧 64 + 1、历史每帧 4 + 1 个 token；文字动作用正则抠出来 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/04-navid-io.html">▶</a> | N07–N08 | 正文完成，练习待作答 |
| [5](https://wikieden.github.io/embodied-navigation-vln/lessons/05-token-budget.html) | 长视频 token 预算：合并、池化、按预算采样 | Uni-NaVid 三级合并；NavFoM 的 BATS 按遗忘曲线在预算内挑帧 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/05-token-budget.html">▶</a> | N09–N10 | 正文完成，练习待作答 |
| [6](https://wikieden.github.io/embodied-navigation-vln/lessons/06-action-interface.html) | 动作接口之争：离散动作 / 语言化中层动作 / 像素目标 / 连续轨迹 | 越往高层越能跨机器人，但要有人翻译成动作 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/06-action-interface.html">▶</a> | N11–N12 | 正文完成，练习待作答 |
| [7](https://wikieden.github.io/embodied-navigation-vln/lessons/07-dual-system.html) | 双系统：慢的想、快的走，中间传什么 | DualVLN：2 Hz VLM 给像素目标 + 潜向量，30 Hz DiT 出 32 个航点 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/07-dual-system.html">▶</a> | N13–N14 | 正文完成，练习待作答 |
| [8](https://wikieden.github.io/embodied-navigation-vln/lessons/08-cross-embodiment.html) | 跨本体：一个模型怎么跑四足、无人机和车 | TVI token 标出时刻和视角；轨迹归一化后按本体缩放成米 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/08-cross-embodiment.html">▶</a> | N15–N16 | 正文完成，练习待作答 |
| [9](https://wikieden.github.io/embodied-navigation-vln/lessons/09-world-model.html) | 导航世界模型：先想象再走 | NWM 给候选排序或用 CEM 自己规划；太慢，2026 年转去造数据 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/09-world-model.html">▶</a> | N17–N18 | 正文完成，练习待作答 |
| [10](https://wikieden.github.io/embodied-navigation-vln/lessons/10-spatial-memory.html) | 长期空间记忆：LingBot-Map 建图，LingBot-Navi 记住场景 | 三种上下文让 1 万帧也不爆；一个体素一个特征 token，跨请求记住场景 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/10-spatial-memory.html">▶</a> | N19–N20 | 正文完成，练习待作答 |
| [11](https://wikieden.github.io/embodied-navigation-vln/lessons/11-sim2real.html) | 仿真到真机：掉点在哪、怎么诊断 | 仿真 61% / 66%，真机 22% / 51%；先看 OSR，再用几个差定位 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/11-sim2real.html">▶</a> | N21–N22 | 正文完成，练习待作答 |
| [12](https://wikieden.github.io/embodied-navigation-vln/lessons/12-my-stack.html) | 我做的具身大脑与 TempoMem，以及可以直接用的后训练模型 | TempoMem 是机器人的空间记忆层；Chronotope 把眼、记忆、脑、身体拆成可换的几层 | <a href="https://wikieden.github.io/embodied-navigation-vln/animations/12-my-stack.html">▶</a> | N23–N24 | 正文完成，练习待作答 |

## 联系与合作

欢迎来信：<wikieden@gmail.com>。可以合作的方向：

- 讲义勘误与建议
- 课程 / 企业内训
- 内容合作与转载授权
- 赞助本系列持续更新

赞助请发邮件联系。

---

本仓库由私有学习仓库里的脚本 `tools/publish-transformer/build.py` 自动生成，内容摘自讲义目录，不要直接修改这里的文件。
