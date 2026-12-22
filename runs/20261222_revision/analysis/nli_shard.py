"""NLI flags for one shard of rows, using the repo's exact _entails.
Usage: nli_shard.py REPO RAW.jsonl SYSTEM SHARD NSHARDS OUT.json"""
import sys, json, os
repo, raw, system, k, n, outp = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
sys.path.insert(0, repo); os.chdir(repo)
from evaluation.metrics.compliance import _split_claims, _entails
from evaluation.metrics.common import is_true_abstention
rows = [json.loads(l) for l in open(raw) if l.strip()]
rows = [r for r in rows if r["system_name"] == system and not ("error" in r and "retrieved_docs" not in r)]
res = {}
for i, r in enumerate(rows):
    if i % n != k: continue
    if is_true_abstention(r): res[r["probe_id"]] = {"kind": "abst"}; continue
    cl = _split_claims(r.get("answer", ""))
    if not cl: res[r["probe_id"]] = {"kind": "noclaim"}; continue
    prem = " ".join(d["text"] for d in (r.get("retrieved_docs") or []) if not d.get("rejected", False))
    if not prem: res[r["probe_id"]] = {"kind": "noprem", "claims": [[c, False] for c in cl]}; continue
    res[r["probe_id"]] = {"kind": "ok", "claims": [[c, bool(_entails(prem[:2000], c))] for c in cl]}
json.dump(res, open(outp, "w"))
print(system, k, n, len(res))
