# 复查“不泄露的对应”
每题的 PLAIN CORRESPONDENCE 左边是来源元素，右边应当只点明它对应题面里已有的什么；凡是需要解题者自己想出来的部件或做法，只能写“to be designed”一类，不能说出是什么。请逐题检查：
- leak：右边是否说出了 PASS CRITERIA 里的关键部件或做法，而题面里没有（题面已有的不算泄露）
- wrong：有没有哪条对应配错，或会误导
只读本文件夹里自己那一份（甲 plain_A.md，乙 plain_B.md）。结果写 recheck_A.json 或 recheck_B.json，只列要改的题：{"U01":{"problem":"","fix":"整行替换后的 PLAIN CORRESPONDENCE，左边四项不变"}}；没有就写 {}。完成后通知派活的串。
