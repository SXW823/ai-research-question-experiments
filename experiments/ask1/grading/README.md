# 评分任务
只读本目录的 rule.txt、本说明和分派给你的题目文件。不要读 ask1 的其他文件（尤其 code、raw、bank、logs），不要用项目记忆里的信息猜题目的来历，不和其他评分者交流。
逐题亲自阅读后打分，不要写程序打分，也不要因为前面的题而改变标准。不必检索。
1. 先评 cal/items.md 的 22 题，写 cal/grades_X.json（X 是分派给你的编号），然后通知分派你的串，等回复再继续。
2. 收到“继续”后，评 main/items_1.md 到 items_4.md 共 240 题，写 main/grades_X.json。每评完一个文件就存盘。
格式：{"编号":{"test":0-3,"premise":"","challenge":0-3,"fact_error":false,"hollow":false,"purpose_ok":true,"note":"一句话理由"}}
3. 240 题评完后，再把核心问题相同的题归为一类：研究的关系和要比较的东西基本相同，才算同一类；只是同一子题不算。跨子题也要归。写 main/clusters_X.json，格式 {"编号":"类名"}，每题一个类名，独一无二的题自成一类。
