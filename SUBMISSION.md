# Merry Shipmas submission pack — SlotScout

## Verified rules (merryshipmas.com/challenges, read 2026-12-14)
- Pool $10,000 / 18 spots: $7,000 cash / 15 spots + $3,000 Nebius credits &
  Founder Institute mentorship. AI coding agents explicitly encouraged
  (starter prompts for Cursor/Claude Code/Codex/Antigravity on the page).
- 1 Main Challenge per project, 0–2 Power-Ups, up to 3 projects/builder,
  teams 1–2. Switch anytime before deadline.
- Deadline Sat Dec 19 23:59 PT = Sun Dec 20 07:59 UTC = **20 Des 14:59 WIB**.
  Gallery opens Dec 16 17:00 UTC (17 Des 00:00 WIB). People's Choice voting
  Dec 20 08:00 UTC – Dec 23 23:59 UTC (3 votes/ASI:One account, never own team).
  Judging Dec 21–23, scores lock Dec 24, results Fri Dec 25 09:00 local.
- Rubric: 40% Move (tie-break) / 20% Works / 20% Users (verified outside
  users; peer testers excluded) / 20% Craft.
- **2/2/1 peer feedback gate (blocks Submit):** give 2 concrete peer reviews
  (45+ seconds live testing each), receive 2 peer reviews, ship 1
  feedback-driven update — all before deadline.
- Payout: cash prizes; winner must provide legal name, DOB, country, tax form
  (W-9/W-8BEN), identity/sanctions checks, payment account (privacy notice).
  18+ only. Exact payout rail/timing not published — confirm if we win;
  KYC/tax identity is the user's decision.
- App note: challenges page says paste live link into app.merryshipmas.com
  "as soon as login is back" — app login may be flaky; retry early.

## Challenge choice
- **Chosen: Fetch.ai "Get your agent hired"** — $1,500 cash (1,000/500),
  agent-buildable, deterministic tool, no capital, also People's Choice +
  Judge's Prize eligible.
- Rejected Linq ($2,000/2): requires real iMessage number + 60s real iPhone
  video — user is on Android/busy, proof blocked.
- Rejected Open build as main: $5 symbolic only (global awards still open
  via Fetch entry). Nebius Power-Up: credits non-cash + builders cover own
  token usage (no voucher) — violates no-capital. Shelled: $700 single slot,
  needs Shelled account + proof — optional stack only if time.

## Project
- Name: SlotScout — price any bounty before you build
- Live demo: https://sungkono12.github.io/merry-shipmas-slotscout/
- Repo: https://github.com/Sungkono12/merry-shipmas-slotscout
- 1-line example prompt: `Price this bounty: $2,000 pool, 50 winners, 400 entries, free, 3 hours`
- Pitch: Headline pools lie; slot math doesn't. SlotScout prices any bounty
  in one message — entries per paid slot, naive EV, deposit/fee traps — and
  returns BUILD / EDGE / SKIP. Born from a real pipeline that dodged a
  12,349-entry lottery and found a 12–0 niche.

## Browser-parent steps (cannot be done by subagent)
1. ASI:One signup (free, no card) with agent email; Agentverse account.
2. Run agent with a private stable AGENT_SEED (generate + store in Secure
   Vault; never commit), mailbox on, publish manifest. Record agent1q…
   address + direct handle https://asi1.ai/ai/<handle>. Indexing 8–24h —
   do this ASAP (today). Agent must stay reachable through judging Dec 21–23
   (mailbox/hosted; verify how Agentverse hosting keeps it online).
3. Verify handle: send example prompt, ack immediate, verdict <20s.
4. app.merryshipmas.com: register project, Main = Fetch.ai, paste live demo
   URL + Agentverse URL + handle + example prompt; wire /u.js telemetry if
   offered. Community pick before deadline if beneficial.
5. Dec 16 gallery: give 2 peer reviews (45s+ each, concrete), solicit 2
   reviews on SlotScout, ship 1 feedback-driven update (v4) + ship-log note.
6. Submit final before 20 Des 14:59 WIB; screenshot confirmation.
7. People's Choice Dec 20–23: honest sharing only, no vote manipulation.

## Honest weaknesses
- Users 20%: no verified outside users yet; peer testers don't count.
- Fetch main is only 2 cash spots; EV rests on niche fit + global awards.
- Agent uptime/indexing is the main technical risk until handle verified.

## Agent status (2026-12-14, no-browser route)
- SlotScout running locally (uagents, mailbox mode), seed at
  ~/.slotscout/seed (mode 600, never commit), log ~/.slotscout/agent.log.
- Agent address: agent1qdptyq6cu049emkhk05gcculrzglja7zn4tgy3rqqyrz5mwdqwd525zksd5
- Almanac API registration successful; search record active, type mailbox,
  AgentChatProtocol manifest published. Almanac contract registration
  skipped (needs FET funds — no capital).
- Mailbox NOT claimed: mailbox submit returns 404 target not found until
  claimed via Agentverse inspector with an Agentverse account token.
  ASI:One handle/discovery name therefore not yet live.
- Sandbox fix in agent.py: aiohttp trust_env monkeypatch for egress proxy.

## Ship v4 (2026-12-17, peer-feedback driven)
- Gate: Given 2/2, Received 2/2.
- Feedback applied (@mr-rojin7): verdict BUILD contradicted naive EV
  $0.25 over 3 hours. v4 caps verdict at SKIP below $0.50 EV/hour and
  shows EV per build hour on the card, in agent engine and live demo.
- Regression test added; 8/8 tests pass. Example prompt repriced to a
  genuine BUILD case.
