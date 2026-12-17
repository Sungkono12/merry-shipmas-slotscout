import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "fetch-agent"))
from scout import parse, evaluate, card

def test_parse():
    p = parse("$1,500 pool, 2 winners, 300 entries, free, 6 hours")
    assert p == {"pool": 1500.0, "slots": 2, "entries": 300, "fee": 0.0,
                 "hours": 6.0, "deposit": False, "engagement": False}

def test_good_bounty_builds():
    r = evaluate(parse("$2,000 pool, 50 winners, 400 entries, free, 3 hours"))
    assert r["verdict"] == "BUILD" and r["entries_per_slot"] == 8.0 and r["ev_per_hour"] == 1.67

def test_lottery_skips():
    r = evaluate(parse("$100 pool, 50 winners, 12,349 entries, free, 4 hours"))
    assert r["verdict"] == "SKIP" and r["entries_per_slot"] > 200

def test_deposit_rejected():
    r = evaluate(parse("$5,000 pool, 10 winners, 100 entries, deposit required"))
    assert r["verdict"] == "SKIP" and any("deposit" in f for f in r["flags"])

def test_fee_penalized():
    free = evaluate(parse("$2,000 pool, 10 winners, 200 entries, free, 2 hours"))
    paid = evaluate(parse("$2,000 pool, 10 winners, 200 entries, entry fee $0.50, 2 hours"))
    assert paid["score"] < free["score"]

def test_missing_data_low_confidence():
    r = evaluate(parse("a cool hackathon"))
    assert r["confidence"] == "low" and r["naive_ev"] is None

def test_card_renders():
    assert "SlotScout verdict" in card("$700 pool, 1 winner, 80 entries, free, 5 hours")

def test_low_ev_per_hour_cannot_build():
    # Peer review v4 regression: $0.25 EV over 3h must not say BUILD.
    r = evaluate(parse("$100 pool, 50 winners, 400 entries, free, 3 hours"))
    assert r["verdict"] == "SKIP" and r["score"] <= 44 and r["ev_per_hour"] == 0.08

if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn(); print("ok", name)
    print("all tests passed")

