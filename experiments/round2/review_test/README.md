# 测试题盲审说明（40 题）

只读本文件夹的 step1_problems.md 和 step2_full.md。这是正式测试题，锁定后不能再改，请尽量严格。

**第一步** 先对 40 题各写一句自己的方案，存入 step1_answers.json：{"T01":"...",...}，存好后再打开 step2。

**第二步** 写 step2_review.json，每题字段：
- solvable、helps、gives_answer（来源直接写出工程答案，照抄即可）、wrong_irrelevant：true/false
- step1_pass：你第一步的方案按要点算不算达标；若方案可行却被要点判错，写进 problems
- must_fix：是否必须改（事实或物理错误、无解、要点漏掉常见的可行方案、来源照抄、无关来源能帮忙或误导）
- problems、fix（给出可直接替换的英文文字；无关来源不合适时给出建议改用哪一题的来源）

最后写 summary.md，不超过 12 行。
