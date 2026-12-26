# Plan B: retrieving distant analogies with representations (reading, not writing)

English translation of [README.zh.md](README.zh.md). This is a separate line of work, and its outcome cannot rescue S3. Everything below was written before any retrieval result was seen (23 December 2026, 00:40).

**Question:** given only the stem of a control engineering problem, without options or relation name, can we find the mechanism passages from immunology, ecology, neuroscience and economics that share its relation?

**Queries:** stems in wording A. 32 development questions for choosing parameters; 64 test questions, run once.

**Candidates:** 144 relation passages from the 4 non-control disciplines, 24 per relation.

**Methods:**
- hidden_mean: token-averaged activations at one layer of Qwen3-4B.
- hidden_prompted: add "the mechanism needed to solve this problem is" after the stem and "the mechanism described above is" after each passage, then take the last token's activation.
- relation_proj: project those activations onto the subspace spanned by the relation difference vectors of the 144 passages. This uses labels from the candidate library only, not from the questions.

**Rivals:** TF-IDF, averaged word embeddings, and the text embedding model BAAI/bge-base-en-v1.5.

**Primary metric:** share of the top 5 passages with the correct relation (P@5; chance is 16.7%). Secondary: top-1 accuracy, and relation accuracy after averaging similarity by relation.

**Pass criterion:** test P@5 at least 10 points above the strongest text retrieval rival, with p < 0.05 in a paired test.
