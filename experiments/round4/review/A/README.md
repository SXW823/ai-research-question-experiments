# 审题说明（40 题）
题目给一个 40 亿参数的小语言模型作开放式工程设计。锁定后不能再改，请严格。只读本文件夹，不读项目里的其他材料。

**第一步（先存盘，再打开 step2_full.md）** 读 step1_problems.md，每题写一句你自己的方案，存 step1_answers.json：{"U01":"...",...}

**第二步** 写 step2_review.json，每题字段：
- step1_pass：按 PASS CRITERIA 和 SCORING RULE，你第一步的方案是否达标
- must_fix：是否必须改。只在会改变判定或破坏实验时填 true：物理或逻辑错误；题目自相矛盾或无解；常见可行方案被错判为不过；行不通的方案会通过；要点含混，两位称职的评分者会判得不同；题面直接泄露答案；来源直接写出工程答案
- shuffle_ok：SHUFFLED CORRESPONDENCE 是否确实配错（若其中有一条碰巧仍说得通，填 false 并写明是哪条）
- fame：来源的机制作为科普例子是 "famous" 还是 "obscure"
- problem、fix：写明问题，给出可直接替换的英文（注明替换哪个字段 P/S/G/F/R，写出替换后的完整字段）。没有就写空

不挑文字风格。最后写 summary.md，不超过 10 行。写完约 10 秒后重读一次确认存好。
