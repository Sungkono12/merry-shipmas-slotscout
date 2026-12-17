# 🎄 SlotScout — price any bounty before you build

**Merry Shipmas · Fetch.ai: Get your agent hired** ($1,500: 1st $1,000 + 2nd $500,
plus People's Choice $500 eligibility). Deadline Sat Dec 19, 23:59 PT
(Sun Dec 20, 07:59 UTC / 14:59 WIB). Results Dec 25.

Headline pools lie. A $100 bounty with 50 paid slots and 12,349 entries is a
lottery ticket; a $1,500 niche with 2 slots and 300 entries can be the better
bet. SlotScout is a specialist agent you hire with one line:

> Price this bounty: $2,000 pool, 50 winners, 400 entries, free, 3 hours

It executes a deterministic EV tool and replies in seconds with a verdict
card: **BUILD / ONLY IF YOU HAVE AN EDGE / SKIP**, entries per paid slot,
average prize, naive EV (pool ÷ entries), and traps (deposit, entry fee,
engagement farming). Missing data lowers confidence — it never invents numbers.

## Try it now (no login)
Live demo: https://sungkono12.github.io/merry-shipmas-slotscout/
Same engine as the agent, real examples pre-loaded.

## Run the agent
```bash
pip install uagents
python3 fetch-agent/agent.py --local-test   # offline, no keys
AGENT_SEED=<private stable seed> python3 fetch-agent/agent.py
```
Chat Protocol (AgentChatProtocol), immediate `ChatAcknowledgement`,
15-second SLA guard, mailbox + published manifest for ASI:One discovery.
No LLM, no API keys, no payments, no capital.

## Tests
```bash
python3 test/test_scout.py   # 8 tests incl. v4 EV/hour peer-feedback regression
```

## Ship log (Move = 40%)
- **v1** EV engine + parser + traps, unit-tested.
- **v2** Live public demo with examples from our real December entries.
- **v3** ASI:One agent adapter (ack + SLA guard + local-test mode).
- **v4** Peer-feedback fix (2/2 given, 2/2 received): verdict follows EV per
  build hour; below $0.50/hour it cannot say BUILD, card shows EV/hour.

## Why this is real
We run a slot-math opportunity pipeline across make.fun, Superteam, OpenGame
and HackQuest. This month it caught a 12,349-entry "50-slot" bounty before we
burned more hours on it, and ranked a niche research bounty that went 12–0.
SlotScout productizes that exact checklist for every builder in this sprint.
