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
        ("no space left on device", "disk-full.md"),
        ("CPU throttling", "cpu-throttle.md"),
        ("DNS resolution fails", "dns-resolution.md"),
        ("node NotReady", "node-not-ready.md"),
        ("PersistentVolumeClaim stays Pending", "persistent-volume-not-found.md"),
        ("403 Forbidden", "rbac-forbidden.md"),
        ("Ingress stuck Pending", "ingress-not-working.md"),
        ("socket already in use", "systemd-socket-error.md"),
        ("pod logs truncated", "pod-logs-truncated.md"),
        ("swap must be disabled", "node-swap-disabled.md"),
        ("SSH tunnel kubectl", "ssh-tunnel-kubectl.md"),
        ("Wi-Fi instability", "wired-ethernet-required.md"),
        ("kubectl hangs", "kubectl-stuck.md"),
    ],
)
def test_search_finds_right_note(kb, error, expected_file):
    assert kb.search(error)[0][0].path == expected_file


def test_unknown_question_gives_log_tips(kb):
    assert "journalctl" in answer("zzzz qqqq", kb)


def test_fallback_without_model_includes_sources(kb):
    text = answer("exec format error", kb, backends=[])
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
    fake = FakeClient()
    backends = [("HF", fake, "Qwen/test"), ("Groq", fake, "openai/gpt-oss-20b")]
    assert "What is happening" in answer("exec format error", kb, backends)

def test_error_details_shown_when_all_models_fail(kb):
    text = answer("exec format error", kb, [("Groq", BrokenClient(), "openai/gpt-oss-20b")])
    assert "AI model unavailable" in text and "bad request" in text and "buildx" in text


def test_backends_from_environment(monkeypatch):
    from clusterwhisper.assistant import make_backends

    monkeypatch.delenv("HF_TOKEN", raising=False)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    assert make_backends() == []
    monkeypatch.setenv("GROQ_API_KEY", "gsk_test")
    monkeypatch.setenv("HF_TOKEN", "hf_test")
    names = [name for name, _, _ in make_backends()]
    assert names[0] == "Groq" and "Hugging Face" in names


def test_app_ask_returns_answer_and_matched_notes():
    import app

    answer_text, details = app.ask("exec format error")
    assert "buildx" in answer_text or "What is happening" in answer_text
    assert "| Match | Note |" in details


def test_app_ask_empty_input():
    import app

    answer_text, details = app.ask("   ")
    assert "Please paste" in answer_text and details == ""
