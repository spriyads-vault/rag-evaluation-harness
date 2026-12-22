import json, os, sys
exec(open(os.path.expanduser("~/work/combine.py")).read().split("may = by_system")[0])
D2 = D
res = json.load(open(os.path.expanduser("~/work/revision_results.json")))
pp = {}
for C in ["agentic_haiku_loop1", "dense_registry_filter", "corrupt_10", "corrupt_20", "corrupt_30"]:
    rs = [json.loads(l) for l in open(f"{D}/{C}.jsonl")]
    pp[C] = {"sup": sup_pp(rs), "ndcg": ndcg_pp(rs), "rows": {r["probe_id"]: r for r in rs}}
def cmp(a, b, key):
    common = sorted(set(pp[a][key]) & set(pp[b][key])); x = [pp[a][key][i] for i in common]; y = [pp[b][key][i] for i in common]
    o = {"n": len(common), "diff": paired_boot(x, y)}
    if key == "sup":
        b10 = sum(i == 1 and j == 0 for i, j in zip(x, y)); b01 = sum(i == 0 and j == 1 for i, j in zip(x, y))
        o.update(a_only=b10, b_only=b01, p=float(binomtest(b10, b10+b01).pvalue) if b10+b01 else 1.0)
    return o
cs = [cmp(c, "agentic_haiku_loop1", "sup") for c in ["corrupt_10", "corrupt_20", "corrupt_30"]]
for c, h, n in zip(cs, holm([c["p"] for c in cs]), ["corrupt_10", "corrupt_20", "corrupt_30"]):
    c["p_holm"] = h; res["paired"][f"{n}_vs_agentic_haiku_loop1"] = c
    res["paired"][f"{n}_vs_agentic_haiku_loop1_ndcg"] = cmp(n, "agentic_haiku_loop1", "ndcg")
    print(n, {k: v for k, v in c.items()}, "ndcg", res["paired"][f"{n}_vs_agentic_haiku_loop1_ndcg"]["diff"])
json.dump(res, open(os.path.expanduser("~/work/revision_results.json"), "w"), indent=1, default=float)
# false abstentions, May loop1 and haiku
may = by_system([json.loads(l) for l in open(MAY) if l.strip()])
for name, rows in [("may_loop1", may["agentic_loop1"]), ("haiku", list(pp["agentic_haiku_loop1"]["rows"].values()))]:
    fa = [(r["probe_id"], pb[r["probe_id"]].probe_type, r.get("abstention_reason")) for r in rows if is_true_abstention(r) and not pb[r["probe_id"]].should_abstain]
    print(name, "false abstentions", len(fa), fa)
