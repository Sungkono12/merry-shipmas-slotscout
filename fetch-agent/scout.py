"""SlotScout core: price a bounty/hackathon before you build for it.

Deterministic, no network, no LLM. Parses free text like
"$1,500 pool, 2 winners, 300 entries, free, 6 hours to build"
and returns an expected-value verdict card.
"""
import re

NUM = r"([\d][\d,]*(?:\.\d+)?)"


def _num(s):
    return float(s.replace(",", ""))


def parse(text):
    t = text.lower()
    out = {}
    m = re.search(r"\$\s*" + NUM + r"\s*(?:pool|prize|total|cash)?", t)
    if m:
        out["pool"] = _num(m.group(1))
    m = re.search(NUM + r"\s*(?:winner|slot|prize spot|paid place|tempat)", t)
    if m:
        out["slots"] = int(_num(m.group(1)))
    m = re.search(NUM + r"\s*(?:entries|entry|submissions|participants|builders|peserta)", t)
    if m:
        out["entries"] = int(_num(m.group(1)))
    m = re.search(r"(?:fee|entry fee|biaya)\D{0,12}\$\s*" + NUM, t)
    if m:
        out["fee"] = _num(m.group(1))
    elif re.search(r"\bfree\b|gratis|no fee|no entry fee", t):
        out["fee"] = 0.0
    m = re.search(NUM + r"\s*(?:hours?|jam)\b", t)
    if m:
        out["hours"] = _num(m.group(1))
    out["deposit"] = bool(re.search(r"deposit|stake required|top ?up", t))
    out["engagement"] = bool(re.search(r"follow|repost|retweet|tag \d|like and share", t))
    return out


def evaluate(p):
    """Return verdict dict. Missing data lowers confidence, never invented."""
    pool, slots, entries = p.get("pool"), p.get("slots"), p.get("entries")
    fee, hours = p.get("fee"), p.get("hours")
    flags, score = [], 50.0
    eps = entries / slots if entries and slots else None
    naive_ev = pool / entries if pool and entries else None
    avg_prize = pool / slots if pool and slots else None

    if p.get("deposit"):
        flags.append("deposit required — walk away")
        score -= 45
    if fee:
        flags.append(f"entry fee ${fee:g} eats the EV")
        score -= min(30, fee * 20)
    if p.get("engagement"):
        flags.append("engagement farming, not building")
        score -= 20
    if eps is not None:
        if eps <= 20:
            score += 30
        elif eps <= 60:
            score += 18
        elif eps <= 150:
            score += 5
        elif eps <= 400:
            score -= 15
        else:
            score -= 30
        if eps > 150:
            flags.append(f"{eps:,.0f} entries per paid slot — lottery")
    if slots is not None:
        score += 10 if slots >= 20 else 4 if slots >= 5 else -4
    rate = naive_ev / hours if naive_ev is not None and hours else None
    if rate is not None:
        if rate >= 5:
            score += 12
        elif rate >= 2:
            score += 6
        elif rate < 0.5:
            # v4 peer feedback: verdict must follow EV/hour. A low slot
            # count cannot rescue a build that pays cents per hour.
            score = min(score - 12, 44)
            flags.append(
                f"naive EV ${naive_ev:,.2f} for {hours:g}h = ${rate:,.2f}/hour, below the $0.50/hour floor")
    known = sum(k in p for k in ("pool", "slots", "entries", "fee", "hours"))
    confidence = "high" if known >= 4 else "medium" if known >= 3 else "low"
    score = max(0.0, min(100.0, score))
    verdict = ("BUILD" if score >= 65 else
               "ONLY IF YOU HAVE AN EDGE" if score >= 45 else "SKIP")
    return {"score": round(score), "verdict": verdict, "confidence": confidence,
            "entries_per_slot": round(eps, 1) if eps else None,
            "avg_prize": round(avg_prize, 2) if avg_prize else None,
            "naive_ev": round(naive_ev, 2) if naive_ev else None,
            "ev_per_hour": round(rate, 2) if rate is not None else None,
            "flags": flags, "parsed": p}


def card(text):
    r = evaluate(parse(text))
    lines = [f"🎄 SlotScout verdict: {r['verdict']}  ({r['score']}/100, {r['confidence']} confidence)"]
    if r["entries_per_slot"] is not None:
        lines.append(f"• Entries per paid slot: {r['entries_per_slot']:,}")
    if r["avg_prize"] is not None:
        lines.append(f"• Average prize per slot: ${r['avg_prize']:,}")
    if r["naive_ev"] is not None:
        lines.append(f"• Naive EV per entry (pool ÷ entries): ${r['naive_ev']:,}")
    if r.get("ev_per_hour") is not None:
        lines.append(f"• Naive EV per build hour: ${r['ev_per_hour']:,}/hour")
    for f in r["flags"]:
        lines.append(f"• ⚠ {f}")
    lines.append("Slot math beats headline pools: many small slots, few entries, zero fee.")
    lines.append('Try: "$2,000 pool, 50 winners, 400 entries, free, 3 hours"')
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    print(card(" ".join(sys.argv[1:]) or "$2,000 pool, 50 winners, 400 entries, free, 3 hours"))
