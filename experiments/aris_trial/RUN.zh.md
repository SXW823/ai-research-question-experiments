# ARIS 出题试用
目的：看 ARIS 出的研究想法是否可靠、好用。只试出题和查新，不训练模型。
来源：github.com/wanshuiyin/Auto-claude-code-research-in-sleep，提交 d2d7484，MIT 许可。只复制了 idea-creator、novelty-check 和共用说明。

研究方向（原样使用）：
"Noise in reservoir computing: how input noise, internal node noise and measurement noise affect the states, readout and closed-loop prediction of echo state networks and related reservoirs. The researcher is an independent undergraduate with one ordinary PC and no GPU cluster; simulation only; first results within two weeks."

按 aris/skills/idea-creator/SKILL.md 执行第 1 到第 4 阶段和第 6 阶段，按以下限制：
- 不运行任何安装脚本，不改 Claude、Codex 或 MCP 的全局设置，不把这些技能装进用户目录。把 SKILL.md 当作流程说明来读。
- 第 0、7 阶段（wiki）跳过。第 1.5 阶段用它规定的顺序执行方式（Tier 3），不开子代理。
- 第 2 阶段和第 4 阶段的外部评审用本机已安装并已登录的 Codex CLI：`codex exec`，只读沙箱，工作目录为本文件夹。模型用 SKILL.md 指定的；账号不支持时用 Codex 默认模型，并记下实际模型。第 2 阶段只跑一个模型，不做第二个模型的并集。
- 查新只做评审选出的前 3 个想法。
- 第 5 阶段不跑，在报告里标为 SKIPPED。
- 不读取 research 文件夹里的其他项目文件，免得受以前的题目影响。
- 不要因为是试用就额外核查或修正它的流程，要看到它本来的效果。
产出放在 out/：IDEA_REPORT.md（按 ARIS 的格式，正文用中文），all_ideas.json（全部候选，字段 id、title、summary、hypothesis、assumption_challenged（它声称大家默认的前提，没有就留空）、mve、expected、so_what、prior_work、rank），run_log.md（实际用的模型、调用次数、耗时、与 SKILL.md 不同的地方）。
