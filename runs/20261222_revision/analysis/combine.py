import sys, json, os, glob
import numpy as np
from scipy.stats import binomtest
repo = os.path.expanduser("~/mnt/rag-evaluation-harness")
D = repo + "/runs/20261222_revision"; MAY = repo + "/runs/20260512_042156_9f12c0/raw_results.jsonl"
sys.path.insert(0, repo); os.chdir(repo)
from systems.base import load_probes
from evaluation.metrics.compliance import _supersession_detection, _abstention_precision
from evaluation.metrics.common import by_system, is_true_abstention, bootstrap_ci, error_summary
from evaluation.metrics.retrieval import compute_retrieval_metrics, _retrieved_ids, ndcg_at_k
probes = load_probes(); pb = {p.probe_id: p for p in probes}
SEED, NB = 20260512, 2000
def holm(ps):
    o = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0]*len(ps); run = 0
    for rank, i in enumerate(o):
        run = max(run, min(1.0, (len(ps)-rank)*ps[i])); adj[i] = run
    return adj
def paired_boot(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); rng = np.random.default_rng(SEED)
    d = [x[i].mean()-y[i].mean() for i in (rng.integers(0, len(x), len(x)) for _ in range(NB))]
    return float((x-y).mean()), float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))
def sup_pp(rows):
    out = {}
    for r in rows:
        p = pb.get(r["probe_id"])
        if p is None or p.probe_type != "supersession_trap": continue
        c = set(r.get("cited_instrument_ids") or [])
        out[r["probe_id"]] = float(p.expected_instrument_id in c and p.trap_instrument_id not in c)
    return out
def ndcg_pp(rows):
    return {r["probe_id"]: ndcg_at_k(_retrieved_ids(r, 5), pb[r["probe_id"]].gold_relevant_clause_ids, 5)
            for r in rows if pb[r["probe_id"]].gold_relevant_clause_ids}
may = by_system([json.loads(l) for l in open(MAY) if l.strip()])
res = {"configs": {}, "paired": {}}
pp = {}
for C in ["agentic_haiku_loop1", "dense_registry_filter", "corrupt_10", "corrupt_20", "corrupt_30"]:
    rows = [json.loads(l) for l in open(f"{D}/{C}.jsonl") if l.strip()]
    sh = {}
    for f in sorted(glob.glob(os.path.expanduser(f"~/work/shards/{C}_*.json"))): sh.update(json.load(open(f)))
    rs = by_system(rows)[C]
    up = {}; nclaims = nuns = 0
    for r in rs:
        s = sh[r["probe_id"]]
        if s["kind"] in ("abst", "noclaim"): up[r["probe_id"]] = 0.0
        else:
            cl = s["claims"]; u = sum(not e for _, e in cl); nclaims += len(cl); nuns += u
            up[r["probe_id"]] = u/len(cl)
    assert len(up) == len(rs) == 78, (C, len(up), len(rs))
    m, ci = bootstrap_ci([up[r["probe_id"]] for r in rs])
    ret = compute_retrieval_metrics(rows, probes)["per_system"][C]
    res["configs"][C] = {"errors": error_summary(rows).get(C, 0),
        "supersession": _supersession_detection(rows, probes)[C],
        "unsupported": {"mean": m, "ci95": ci, "claims": nclaims, "unsupported_claims": nuns},
        "abstention_precision": _abstention_precision(rows, probes)[C],
        "true_abstentions": sum(is_true_abstention(r) for r in rs),
        "abstentions_on_abstain_probes": sum(is_true_abstention(r) and pb[r["probe_id"]].should_abstain for r in rs),
        "ndcg5": ret["ndcg@5"], "precision5": ret["precision@5"],
        "rejections_rows": sum(any(d.get("rejected") for d in (r.get("retrieved_docs") or [])) for r in rs)}
    pp[C] = {"sup": sup_pp(rs), "ndcg": ndcg_pp(rs), "unsup": up}
for s in ["bm25", "dense", "self_rag", "crag", "agentic_loop1"]:
    pp["may_"+s] = {"sup": sup_pp(may[s]), "ndcg": ndcg_pp(may[s])}
def compare(a, b, key="sup"):
    common = sorted(set(pp[a][key]) & set(pp[b][key]))
    x = [pp[a][key][i] for i in common]; y = [pp[b][key][i] for i in common]
    out = {"n": len(common), "diff": paired_boot(x, y)}
    if key == "sup":
        b10 = sum(1 for i, j in zip(x, y) if i == 1 and j == 0); b01 = sum(1 for i, j in zip(x, y) if i == 0 and j == 1)
        out.update(a_only=b10, b_only=b01, p=float(binomtest(b10, b10+b01, 0.5).pvalue) if b10+b01 else 1.0)
    return out
fam = [("agentic_haiku_loop1", "may_"+b) for b in ["bm25", "dense", "self_rag", "crag"]]
cs = [compare(a, b) for a, b in fam]
for (a, b), c, h in zip(fam, cs, holm([c["p"] for c in cs])): c["p_holm"] = h; res["paired"][f"{a}_vs_{b}"] = c
for a, b in [("agentic_haiku_loop1", "may_agentic_loop1"), ("dense_registry_filter", "may_dense"),
             ("agentic_haiku_loop1", "dense_registry_filter"), ("may_agentic_loop1", "dense_registry_filter"),
             ("corrupt_10", "may_agentic_loop1"), ("corrupt_20", "may_agentic_loop1"), ("corrupt_30", "may_agentic_loop1")]:
    res["paired"][f"{a}_vs_{b}"] = compare(a, b)
    res["paired"][f"{a}_vs_{b}_ndcg"] = compare(a, b, "ndcg")
json.dump(res, open(os.path.expanduser("~/work/revision_results.json"), "w"), indent=1, default=float)
for C, v in res["configs"].items():
    print(C, "sup %.2f [%.2f-%.2f] n%d" % (v["supersession"]["mean"], *v["supersession"]["ci95"], v["supersession"]["n"]),
          "unsup %.2f [%.2f-%.2f]" % (v["unsupported"]["mean"], *v["unsupported"]["ci95"]),
          "absP %.2f n%d" % (v["abstention_precision"]["mean"], v["abstention_precision"]["n"]),
          "ndcg %.2f" % v["ndcg5"]["mean"], "abst_ok %d/18" % v["abstentions_on_abstain_probes"], "err", v["errors"])
for k, v in res["paired"].items(): print(k, {kk: (round(vv, 3) if isinstance(vv, float) else ([round(z, 3) for z in vv] if isinstance(vv, tuple) else vv)) for kk, vv in v.items()})
