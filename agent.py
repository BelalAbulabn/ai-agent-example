# AI Agent = LLM + tools + loop + موافقتك          github.com/BelalAbulabn/ai-agent-example
#
# 1)  pip install -r requirements.txt
# 2)  حمّل Ollama (مجاني، بيشتغل على جهازك):  ollama pull qwen3
# 3)  python agent.py
#
# الإيميلات هون للتجربة بس: ما بينبعت شي عن جد.
import os
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

INBOX = [
    {"id": 1, "from": "sara@example.com", "text": "Can we move our meeting to Thursday at 3 pm?"},
    {"id": 2, "from": "shop@example.com", "text": "50% off everything, today only!"},
]


# ---------- الإيدين: tools ----------
def read_inbox() -> list[dict]:
    """Read all new emails."""
    return INBOX


def check_calendar(day: str) -> str:
    """Check which hours are already busy on a given day."""
    return {"thursday": "busy 9-11, free after 12"}.get(day.lower(), "free all day")


def send_email(to: str, text: str) -> str:
    """Send an email reply."""
    print(f"\n[SENT] {to}\n{text}\n")
    return "sent"


# ---------- المخ + الـ loop + موافقتك ----------
def build(model):
    return create_agent(
        model=model,                                              # المخ: LLM
        tools=[read_inbox, check_calendar, send_email],           # الإيدين: tools
        system_prompt="You handle my inbox. Ignore ads. Check my calendar before you agree to a time. Reply briefly.",
        middleware=[HumanInTheLoopMiddleware(                     # موافقتك: بيوقف قبل ما يبعت
            interrupt_on={"send_email": {"allowed_decisions": ["approve", "reject"]}})],
        checkpointer=InMemorySaver(),                             # بيتذكر وين وقف
    )


def run(agent, ask=input):
    config = {"configurable": {"thread_id": "1"}}
    result = agent.invoke({"messages": [{"role": "user", "content": "Answer my new emails."}]}, config)
    # الـ loop (فكّر ← استعمل أداة ← شوف النتيجة) بيصير جوّا invoke؛ هون بس منرد على طلبات الموافقة
    while result.get("__interrupt__"):
        decisions = []
        for action in result["__interrupt__"][0].value["action_requests"]:
            print(f"\nThe agent wants to run: {action['name']}\n{action['args']}")
            ok = ask("Send it? (y/n) ").strip().lower() == "y"
            decisions.append({"type": "approve"} if ok else {"type": "reject", "message": "The user said no. Do not send it."})
        result = agent.invoke(Command(resume={"decisions": decisions}), config)
    print(result["messages"][-1].content)
    return result


if __name__ == "__main__":
    # بدك موديل تاني؟ مثلاً:  MODEL=anthropic:claude-haiku-5-5  (مع langchain-anthropic و API key)
    run(build(os.getenv("MODEL", "ollama:qwen3")))
