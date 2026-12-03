"""ClusterWhisper web app (Gradio). Runs locally and on Render."""
import os

import gradio as gr

from clusterwhisper.assistant import answer, make_backends
from clusterwhisper.knowledge import KnowledgeBase
from clusterwhisper.readiness import CHECKS, checklist

kb = KnowledgeBase()
backends = make_backends()

EXAMPLES = [
    "Failed to find memory cgroup, you may need to add cgroup_memory=1 cgroup_enable=memory",
    "exec /usr/local/bin/app: exec format error",
    "x509: certificate is valid for 127.0.0.1, not 203.0.113.10",
    "My agent node does not show in kubectl get nodes",
    "Pods on different nodes can't talk to each other",
]


def ask(question: str) -> str:
    return answer(question, kb, backends)


with gr.Blocks(title="ClusterWhisper") as demo:
    gr.Markdown(
        "# ClusterWhisper\n"
        "Troubleshooting help for K3s on edge devices and Raspberry Pi. "
        "Paste an error or describe the problem.\n\n"
        "_Community tool, not affiliated with the K3s project._"
    )
    with gr.Tab("Fix an error"):
        question = gr.Textbox(label="Error message, log lines or problem", lines=6)
        button = gr.Button("Explain and fix", variant="primary")
        output = gr.Markdown()
        gr.Examples(EXAMPLES, inputs=question)
        button.click(ask, inputs=question, outputs=output)
    with gr.Tab("Ready check"):
        gr.Markdown("Tick what is already done on your device.")
        boxes = gr.CheckboxGroup(list(CHECKS), label="Device setup")
        result = gr.Markdown(checklist([]))
        boxes.change(checklist, inputs=boxes, outputs=result)

if __name__ == "__main__":
    # Render and other hosts set PORT. Locally it defaults to 7860.
    demo.launch(server_name="0.0.0.0", server_port=int(os.getenv("PORT", "7860")))
