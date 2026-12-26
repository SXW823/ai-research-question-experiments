# R0 盲审说明

请只读本文件夹的 step1_problems.md 和 step2_full.md，不读项目里的其他材料（会破坏独立性）。题目是给 40 亿参数语言模型做的开放式工程设计题，你负责挑毛病，不必客气。

**第一步（先完成并存盘，再打开 step2）** 对 24 题各写一句你自己想到的方案，再估计一个普通小模型不看任何资料就答对的可能性（低/中/高）。写入 step1_answers.json：{"A01":{"solution":"...","easy":"低"},...}

**第二步** 逐题检查，写入 step2_review.json，每题字段：
- solvable：题目条件自洽、有解（true/false）
- step1_pass：你第一步的方案按达标要点算不算达标；若你认为你的方案其实可行而要点把它判错，写进 problems
- helps：正确来源对解题有实质帮助（true/false）
- gives_answer：来源直接写出了工程答案，照抄即可（true/false；同一机制的故事不算）
- wrong_irrelevant：无关来源确实帮不上这道题（true/false）
- known_mechanism（只填 C 类）：它最像哪种已知工程机制或算法；renamed：结构是否就是一种常见、教科书式机制的换名（true/false），并一句话说明
- problems：题目、要点或角色对应中的歧义、漏洞、错误；没有就写空
- fix：建议怎样改（英文措辞更好），没有就写空

最后在 summary.md 写不超过 15 行的总评。
