# 查文献任务
只读本说明和分派给你的 ../main/items_K.md（K 由分派消息指定，60 题）。不要读 ask1 的其他文件，不要猜题目的来历。
每题用网页检索至少两次，两次措辞要不同，至少一次用英文。写 lit_K.json，每评完一个子题就存盘：
{"编号":{"novelty":"done|partial|none","closest":[{"title":"","url":"","why":"一句话说明重合在哪、差在哪"}],"premise":"","premise_sources":[],"premise_real":true/false/null}}
- novelty：done 表示已有论文用基本相同的比较回答了同一个问题；partial 表示有人做过相近工作，但关键条件或比较不同；none 表示这次没有查到相同工作。拿不准时写 partial，并说明原因。
- closest：最接近的一至三篇，要确实打开过页面。只看到搜索摘要的，在 why 里注明。
- premise：如果题目在挑战储备池计算研究者普遍采用的某个前提或做法，写出这个前提；没有就留空，premise_real 写 null。
- premise_sources：确实采用或依赖这个前提的储备池计算论文链接，至少两篇才写 premise_real=true。题目把前提说得比文献绝对，写 false 并在 closest 之外加 "premise_note"。
不要为了快而省掉检索；不评价题目好坏。写完后通知分派你的串。
