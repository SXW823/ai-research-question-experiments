# ARIS idea-generation trial

English translation of [RUN.zh.md](RUN.zh.md).

**Purpose:** see whether the research ideas ARIS produces are reliable and useful. Only idea generation and novelty checks are tried; no models are trained.

**Source:** github.com/wanshuiyin/Auto-claude-code-research-in-sleep, commit d2d7484, MIT licence. Only idea-creator, novelty-check and the shared notes were copied.

**Research direction (used verbatim):** "Noise in reservoir computing: how input noise, internal node noise and measurement noise affect the states, readout and closed-loop prediction of echo state networks and related reservoirs. The researcher is an independent undergraduate with one ordinary PC and no GPU cluster; simulation only; first results within two weeks."

Phases 1–4 and 6 of idea-creator were followed, with these limits:

- No install scripts, no changes to global settings; SKILL.md was read as a process description.
- Phases 0 and 7 (wiki) were skipped. Phase 1.5 used its sequential mode (Tier 3), without subagents.
- External review in phases 2 and 4 used an installed Codex CLI in a read-only sandbox, with one model. If the specified model was unsupported, the Codex default was used and recorded.
- Novelty checks covered only the top 3 ideas chosen in review.
- Phase 5 was not run and is marked SKIPPED in the report.
- Other project files were not read, to avoid influence from earlier questions.
- The process was not corrected or given extra checks, so that its normal behaviour could be seen.

The output is in `out/`: `IDEA_REPORT.md` (Chinese text in the ARIS format) and `all_ideas.json` (all candidates).
