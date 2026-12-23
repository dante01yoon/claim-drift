from pipeline import evidence_gate, quote_gate

C = [{"id": "c1", "claim": "x", "quote": "Pro is  $20"}, {"id": "c2", "claim": "y", "quote": "Pro is $25"}]
ok, dropped = quote_gate(C, "The Pro is $20 a month")
assert [c["id"] for c in ok] == ["c1"] and [c["id"] for c in dropped] == ["c2"]

S = {"u": "Opus costs $4 today"}
k = lambda i, v, e, u="u": {"id": i, "verdict": v, "evidence": e, "source_url": u}
good, bad = evidence_gate(C, [k("c1", "outdated", "Opus costs $4")], S)
assert set(good) == {"c1"} and set(bad) == {"c2"}  # a missing verdict is not a pass
good, bad = evidence_gate(C, [k("c1", "current", "Opus costs $5"), k("c2", "current", "Opus costs $4", "other")], S)
assert not good and set(bad) == {"c1", "c2"}  # invented evidence, wrong source
good, bad = evidence_gate(C, [k("c1", "not_found", ""), k("c2", "current", "")], S)
assert set(good) == {"c1"} and set(bad) == {"c2"}
print("ok")
