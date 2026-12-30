# 指数多个非整数考拉兹循环具有整数一阶观测

MoZiling8 · 数学预印本 · v1.0.0 · 2026 年 12 月 30 日

[英文正文](paper/gates.pdf) · [中文证明导读](paper/zh-CN.md) · [复算说明](REPRODUCE.md) · [发行页](https://github.com/MoZiling8/collatz-integral-readings/releases/tag/v1.0.0) · [English](README.md)

**首个反例由 nero-oss 给出。** [原始 Lean 证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/31c79584829ceaf49973de05c7dfaeb0206c973e/lean/Conjectures/Cuts/Refute54a7500adf96c4edeef54e32.lean)反驳了[一阶奇偶观测问题 FC6](https://www.goldbach.tech/api/v1/tasks/L-collatz-integer-single-tag)。原作者设计了九种七位排列，证明了对所有平移成立的相关消去恒等式，并借助第三个周期和掩码得到本原反例。本文沿用这些构造，研究改变辅助符号序列后能产生多少个不同的循环。

1. 在论文的奇长、互素条件下，给出固定模数的精确分母公式。门序列的长度和正号数决定观测分母。
2. 对一列无穷增长的周期 $n$，按循环平移去重后，至少有 $2^{n/(8\,334\,900)-o(n)}$ 个本原非整数有理圈的全部一阶读数都是整数。
3. 对两段门序列，若允许循环旋转并要求底词与连接字的总长为 $o(n)$，则最少固定幂块数恰为 1,190,700。这个数字只针对该族。正整数考拉兹猜想仍未解决。

MoZiling8 负责研究方向、问题选择、核查安排和发表决定。本文主要由 OpenAI Codex（GPT-6）推导、编程、核验、检索和写作。Lean 核验了两段门的无穷族和带前提的标记计数引理。没有声称全文经过形式化验证、独立人工核验或同行评审。

[原作者贡献及改动说明](THIRD_PARTY.md) · [人机分工](docs/provenance.md) · [英文源稿](paper/gates.tex) · [文件校验](SHA256SUMS.txt)
