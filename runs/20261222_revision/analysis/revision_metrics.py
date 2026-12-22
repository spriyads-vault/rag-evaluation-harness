"""Metrics for the revision, using the repo's own metric functions.
Usage: revision_metrics.py REPO RAW.jsonl SYSTEMS(comma or '') OUT.json"""
import sys, json, os
repo, raw, systems, outp = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
sys.path.insert(0, repo); os.chdir(repo)
from systems.base import load_probes
from evaluation.metrics.compliance import (_supersession_detection, _abstention_precision,
                                           _split_claims, _entails)
from evaluation.metrics.common import by_system, is_true_abstention, bootstrap_ci, error_summary
from evaluation.metrics.retrieval import compute_retrieval_metrics
rows = [json.loads(l) for l in open(raw) if l.strip()]
if systems:
    keep = set(systems.split(","))
    rows = [r for r in rows if r["system_name"] in keep]
probes = load_probes()
res = {"n_rows": len(rows), "errors": error_summary(rows),
       "supersession": _supersession_detection(rows, probes),
       "abstention_precision": _abstention_precision(rows, probes),
       "retrieval": compute_retrieval_metrics(rows, probes),
       "abstentions": {s: sum(is_true_abstention(r) for r in rs) for s, rs in by_system(rows).items()}}
from evaluation.metrics.compliance import _nli_pipeline
jobs, plan = [], {}
for s, srows in by_system(rows).items():
    plan[s] = []
    for r in srows:
        if is_true_abstention(r):
            plan[s].append((r["probe_id"], "abst", None)); continue
        cl = _split_claims(r.get("answer", ""))
        if not cl:
            plan[s].append((r["probe_id"], "noclaim", None)); continue
        prem = " ".join(d["text"] for d in (r.get("retrieved_docs") or []) if not d.get("rejected", False))
        if not prem:
            plan[s].append((r["probe_id"], "noprem", cl)); continue
        idx = []
        for c in cl:
            idx.append(len(jobs)); jobs.append((prem[:2000], c))
        plan[s].append((r["probe_id"], "ok", list(zip(cl, idx))))
pipe = _nli_pipeline()
outs = pipe([f"{p} [SEP] {h}" for p, h in jobs], batch_size=8) if jobs else []
ent = []
for o in outs:
    if isinstance(o, list) and o and isinstance(o[0], list): o = o[0]
    ent.append(any(d["label"].lower() == "entailment" and d["score"] > 0.5 for d in o))
unsup, detail = {}, []
for s, items in plan.items():
    pairs = []
    for pid, kind, data in items:
        if kind in ("abst", "noclaim"):
            pairs.append((pid, 0.0))
        elif kind == "noprem":
            pairs.append((pid, 1.0))
            detail += [{"system": s, "probe_id": pid, "claim": c, "entailed": False, "empty_premise": True} for c in data]
        else:
            u = 0
            for c, i in data:
                u += (not ent[i]); detail.append({"system": s, "probe_id": pid, "claim": c, "entailed": bool(ent[i])})
            pairs.append((pid, u / len(data)))
    m, ci = bootstrap_ci([v for _, v in pairs])
    unsup[s] = {"n": len(pairs), "mean": m, "ci95": ci, "per_probe": dict(pairs)}
res["unsupported"] = unsup
res["claims"] = detail
json.dump(res, open(outp, "w"), indent=1, default=str)
for s in unsup:
    print(s, "sup", round(res["supersession"].get(s, {}).get("mean", float("nan")), 3),
          "unsup", round(unsup[s]["mean"], 3), "abstP", round(res["abstention_precision"][s]["mean"], 3),
          "ndcg", round(res["retrieval"]["per_system"][s]["ndcg@5"]["mean"], 3), "err", res["errors"].get(s, 0))
