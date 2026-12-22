"""Runs the whole agent with a scripted model: no Ollama, no API key needed.   python -m pytest"""
import sys
from pathlib import Path

import pytest
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage

sys.path.insert(0, str(Path(__file__).parent.parent))
import agent


class ScriptedModel(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


def tool_call(name, args, id):
    return AIMessage("", tool_calls=[{"name": name, "args": args, "id": id}])


@pytest.mark.parametrize("answer, expected", [("y", ["sara@example.com"]), ("n", [])])
def test_email_is_only_sent_after_approval(monkeypatch, answer, expected):
    sent = []

    def send_email(to: str, text: str) -> str:
        """Send an email reply."""
        sent.append(to)
        return "sent"

    monkeypatch.setattr(agent, "send_email", send_email)
    model = ScriptedModel(messages=iter([
        tool_call("read_inbox", {}, "1"),
        tool_call("check_calendar", {"day": "Thursday"}, "2"),
        tool_call("send_email", {"to": "sara@example.com", "text": "Thursday 3 pm works."}, "3"),
        AIMessage("Done."),
    ]))

    agent.run(agent.build(model), ask=lambda question: answer)

    assert sent == expected
