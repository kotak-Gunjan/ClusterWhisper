import pytest

from clusterwhisper.assistant import answer
from clusterwhisper.knowledge import KnowledgeBase
from clusterwhisper.readiness import CHECKS, checklist


@pytest.fixture(scope="module")
def kb():
    return KnowledgeBase()


@pytest.mark.parametrize(
    "error, expected_file",
    [
        ("Failed to find memory cgroup", "pi-memory-cgroups.md"),
        ("exec format error", "image-arch.md"),
        ("x509: certificate is valid for 127.0.0.1", "tls-san.md"),
        ("agent 401 Unauthorized token", "agent-join.md"),
        ("pod ImagePullBackOff", "imagepull.md"),
        ("pvc waiting for first consumer", "pending-pvc.md"),
        ("pods on different nodes cannot reach each other", "ports-firewall.md"),
        ("wrong interface wireguard tailscale node-ip", "flannel-iface.md"),
    ],
)
def test_search_finds_right_note(kb, error, expected_file):
    assert kb.search(error)[0][0].path == expected_file


def test_unknown_question_gives_log_tips(kb):
    assert "journalctl" in answer("zzzz qqqq", kb)


def test_fallback_without_model_includes_sources(kb):
    text = answer("exec format error", kb, client=None)
    assert "buildx" in text and "Sources" in text


def test_checklist_scores():
    assert "0/" in checklist([])
    assert "All set" in checklist(list(CHECKS))


class FakeClient:
    """Fails for the first model, answers for the second."""

    def chat_completion(self, model, **kwargs):
        from types import SimpleNamespace as NS
        if model.startswith("Qwen"):
            raise ValueError("model busy")
        return NS(choices=[NS(message=NS(content="**What is happening:** test"))])

class BrokenClient:
    def chat_completion(self, model, **kwargs):
        raise ValueError("bad request")

def test_second_model_used_when_first_fails(kb):
    assert "What is happening" in answer("exec format error", kb, client=FakeClient())

def test_error_details_shown_when_all_models_fail(kb):
    text = answer("exec format error", kb, client=BrokenClient())
    assert "AI model unavailable" in text and "bad request" in text and "buildx" in text
