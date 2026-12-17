"""SlotScout — ASI:One specialist agent (Fetch.ai, Merry Shipmas).

Hire it with one line:
  "Price this bounty: $2,000 pool, 50 winners, 400 entries, free, 3 hours"

Deterministic tool execution (scout.py), immediate ChatAcknowledgement,
15s SLA guard. No LLM, no API keys, no payments.
Run:  AGENT_SEED=<private stable seed> python3 agent.py
Local check without network:  python3 agent.py --local-test
"""
import asyncio
import os
import sys

from scout import card

AGENT_SLA_SECONDS = 15


def run_specialist_task(text: str) -> str:
    return card(text)


def local_test() -> None:
    for sample in [
        "$2,000 pool, 50 winners, 400 entries, free, 3 hours",
        "$100 pool, 50 winners, 12,349 entries, free, 4 hours",
        "Price this: $1,500 pool, 2 winners, 300 entries, free, 6 hours",
    ]:
        print(run_specialist_task(sample), "\n---")
    print("local-test ok")


def main() -> None:
    if "--local-test" in sys.argv:
        local_test()
        return

    from datetime import datetime, timezone
    from uuid import uuid4

    # Sandbox egress goes through an HTTP proxy; aiohttp ignores env
    # proxies unless trust_env=True, which uagents does not set.
    import aiohttp

    _orig_session = aiohttp.ClientSession

    def _session(*args, **kwargs):
        kwargs.setdefault("trust_env", True)
        return _orig_session(*args, **kwargs)

    aiohttp.ClientSession = _session

    from uagents import Agent, Context, Protocol
    from uagents_core.contrib.protocols.chat import (
        ChatAcknowledgement,
        ChatMessage,
        TextContent,
        chat_protocol_spec,
    )

    seed = os.environ.get("AGENT_SEED")
    if not seed:
        raise SystemExit("Set AGENT_SEED (private, stable) before running.")

    agent = Agent(
        name="slotscout",
        seed=seed,
        port=8001,
        mailbox=True,
        publish_agent_details=True,
        description=(
            "SlotScout prices any bounty or hackathon by slot math in one "
            "message: entries per paid slot, naive EV, deposit/fee traps, "
            "and a BUILD / ONLY IF YOU HAVE AN EDGE / SKIP verdict. "
            "Try: Price this bounty: $2,000 pool, 50 winners, 400 entries, "
            "free, 3 hours"
        ),
        readme_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "README.md"),
    )
    protocol = Protocol(spec=chat_protocol_spec)

    @protocol.on_message(ChatMessage)
    async def handle_message(ctx: Context, sender: str, msg: ChatMessage):
        await ctx.send(
            sender,
            ChatAcknowledgement(
                timestamp=datetime.now(timezone.utc),
                acknowledged_msg_id=msg.msg_id,
            ),
        )
        text = " ".join(
            c.text for c in msg.content if isinstance(c, TextContent)
        ).strip()
        try:
            reply = await asyncio.wait_for(
                asyncio.to_thread(run_specialist_task, text),
                timeout=AGENT_SLA_SECONDS,
            )
        except asyncio.TimeoutError:
            reply = "SlotScout timed out — try again with pool, winners, entries, fee, hours."
        await ctx.send(
            sender,
            ChatMessage(
                timestamp=datetime.now(timezone.utc),
                msg_id=uuid4(),
                content=[TextContent(type="text", text=reply)],
            ),
        )

    @protocol.on_message(ChatAcknowledgement)
    async def handle_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
        ctx.logger.info(f"ack from {sender}: {msg.acknowledged_msg_id}")

    agent.include(protocol, publish_manifest=True)
    print(f"SlotScout address: {agent.address}")
    agent.run()


if __name__ == "__main__":
    main()
