import json, os, sys, random
repo = os.path.expanduser("~/mnt/rag-evaluation-harness"); sys.path.insert(0, repo); os.chdir(repo)
from evaluation.metrics.compliance import _entails
from evaluation.metrics.common import is_true_abstention
MAY = repo + "/runs/20260512_042156_9f12c0/raw_results.jsonl"
probes = {p["probe_id"]: p for p in (json.loads(l) for l in open("probes.jsonl"))}
rows = {r["probe_id"]: r for r in (json.loads(l) for l in open(MAY)) if r["system_name"] == "agentic_loop1"}
fa = []
for pid, r in rows.items():
    p = probes[pid]
    if is_true_abstention(r) and not p["should_abstain"]:
        kept = [d["clause_id"] for d in r["retrieved_docs"] if not d.get("rejected")]
        fa.append({"probe_id": pid, "query": p["query"], "gold_in_kept": bool(set(kept) & set(p["gold_relevant_clause_ids"])),
                   "n_kept": len(kept), "answer": r["answer"][:300]})
m = json.load(open(os.path.expanduser("~/work/may_loop1.json")))
uns = [c for c in m["claims"] if not c["entailed"]]
random.seed(20260512); idx = sorted(random.sample(range(len(uns)), 20))
sample = []
for i in idx:
    c = uns[i]; r = rows[c["probe_id"]]
    docs = [d for d in r["retrieved_docs"] if not d.get("rejected")]
    prem = " ".join(d["text"] for d in docs)
    best = [d["clause_id"] for d in docs if _entails(d["text"][:2000], c["claim"])]
    sample.append({"probe_id": c["probe_id"], "query": probes[c["probe_id"]]["query"], "claim": c["claim"],
                   "premise_len": len(prem), "entailing_chunks": best,
                   "chunks": [{"id": d["clause_id"], "text": d["text"][:1200]} for d in docs]})
json.dump({"n_claims": len(m["claims"]), "n_unsupported": len(uns), "false_abstentions": fa, "sample": sample},
          open(os.path.expanduser("~/work/error_analysis.json"), "w"), indent=1)
print("claims", len(m["claims"]), "unsupported", len(uns))
for f in fa: print("FA", f["probe_id"], "gold_in_kept", f["gold_in_kept"], "kept", f["n_kept"])
print("sample: entailed by single chunk", sum(bool(s["entailing_chunks"]) for s in sample), "premise>2000", sum(s["premise_len"] > 2000 for s in sample))
