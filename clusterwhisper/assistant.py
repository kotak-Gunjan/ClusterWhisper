"""Turn matched notes into an answer, using a free Hugging Face model when available."""
import os

from huggingface_hub import InferenceClient

from .knowledge import KnowledgeBase

MODEL_ID = os.getenv("MODEL_ID", "Qwen/Qwen2.5-7B-Instruct")

SYSTEM_PROMPT = """You are ClusterWhisper, a friendly helper for K3s clusters on edge devices and Raspberry Pi.
Answer using ONLY the notes provided. If the notes do not cover the problem, say so and suggest which logs to collect.
Format the answer as:
**What is happening:** one or two plain sentences
**Likely cause:** one sentence
**Fix:** numbered steps with commands in code blocks
Keep it short and beginner friendly."""


def build_context(matches) -> str:
    return "\n\n".join(f"### {n.title}\nSource: {n.source}\n{n.body}" for n, _ in matches)


def sources_md(matches) -> str:
    lines = [f"- [{n.title}]({n.source})" for n, _ in matches if n.source]
    return "\n\n**Sources:**\n" + "\n".join(lines) if lines else ""


def fallback_answer(matches) -> str:
    """Used when no AI model is configured: show the best matching note directly."""
    note = matches[0][0]
    return f"**Closest match: {note.title}**\n\n{note.body}"


def answer(question: str, kb: KnowledgeBase, client: InferenceClient | None = None) -> str:
    matches = kb.search(question)
    if not matches:
        return (
            "I couldn't find a matching problem in my notes yet.\n\n"
            "Useful things to collect:\n"
            "- `sudo journalctl -u k3s -n 100` (or `k3s-agent` on agents)\n"
            "- `kubectl describe pod <pod>` and look at Events\n"
            "- `kubectl get nodes -o wide`"
        )

    if client is None:
        return fallback_answer(matches) + sources_md(matches)

    try:
        reply = client.chat_completion(
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Notes:\n{build_context(matches)}\n\nProblem:\n{question}"},
            ],
            max_tokens=600,
            temperature=0.2,
        )
        text = reply.choices[0].message.content
    except Exception as err:  # keep the app useful if the model is busy
        text = fallback_answer(matches) + f"\n\n_(AI model unavailable: {type(err).__name__})_"
    return text + sources_md(matches)


def make_client() -> InferenceClient | None:
    token = os.getenv("HF_TOKEN")
    return InferenceClient(model=MODEL_ID, token=token) if token else None
