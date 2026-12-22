# Run outputs

This folder is ignored by git except for the two runs below, which the Discover Cities paper reports.

## 20260512_042156_9f12c0 (main run, May 2026)

`raw_results.jsonl`: one row per execution, 78 probes x 6 systems (468 rows, 12 failed after retries).
The metrics in the paper are computed from this file by `evaluation/metrics/`.

## 20261222_revision (revision runs, 22 December 2026)

Run with `run_revision.py`. Every configuration uses claude-haiku-4-5 at temperature 0 and works on copies
of the index and registry, so the originals are never changed. Cost USD 1.41, 390 executions, no failures.

| File | Configuration |
|---|---|
| `agentic_haiku_loop1.jsonl` | proposed framework, one re-retrieval loop, with the baselines' generator |
| `dense_registry_filter.jsonl` | Dense RAG with the registry check applied to its five chunks, no agents |
| `corrupt_10.jsonl`, `corrupt_20.jsonl`, `corrupt_30.jsonl` | proposed framework with 1, 2 and 3 of the 10 registry entries given the wrong status (listed in `meta.json`) |

`analysis/` holds the scoring and its results:

- `revision_results.json`: all metrics and paired tests reported in Section 5.3.7.
- `nli_shards/`: per-sentence NLI scores, computed with the repo's own `_entails` function.
- `error_analysis.json` and `error_analysis_and_registry_check.md`: the 20-sentence error analysis of
  unsupported assertions and the check of the registry against EUR-Lex and the ISO and IEC catalogues.
- `revision_metrics.py`, `nli_shard.py`, `run_shard.sh`, `combine.py`, `extra.py`, `ea2.py`: the scripts used.
  They were run in a separate Linux environment, so the paths at the top of `combine.py`, `extra.py` and
  `ea2.py` need adjusting to rerun them.

Reproduce the runs (costs about USD 1.50):

```
uv run python runs/20261222_revision/run_revision.py "$PWD" /tmp/rag_revision_work "$PWD/runs/20261222_revision"
```
