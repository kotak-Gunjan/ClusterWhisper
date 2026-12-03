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


# Custom theme with portfolio colours (cool blues and clean look)
theme = gr.themes.Soft(
    primary_hue="blue",
    secondary_hue="slate",
    neutral_hue="slate",
).set(
    body_text_color="#1f2937",
    block_border_width="1px",
    block_shadow="0 1px 3px 0 rgba(0, 0, 0, 0.1)",
)

with gr.Blocks(title="ClusterWhisper", theme=theme, css="""
    .header-container { text-align: center; margin-bottom: 1.5rem; }
    .header-container h1 { font-size: 2rem; margin: 0.5rem 0; color: #1e40af; font-weight: 700; }
    .tagline { font-size: 1.1rem; color: #64748b; margin-bottom: 0.5rem; }
    .footer-container { 
        text-align: center; 
        margin-top: 2rem; 
        padding-top: 1rem; 
        border-top: 1px solid #e2e8f0;
        font-size: 0.9rem;
        color: #64748b;
    }
    .footer-container a { color: #3b82f6; text-decoration: none; }
    .footer-container a:hover { text-decoration: underline; }
    .input-section { gap: 1rem; }
    .output-section { gap: 1rem; }
""") as demo:
    # Header
    with gr.Group():
        gr.Markdown('<div class="header-container">', show_label=False)
        gr.Markdown("# 🛠️ ClusterWhisper", show_label=False)
        gr.Markdown('<p class="tagline">Troubleshooting help for K3s on edge devices and Raspberry Pi</p>', show_label=False)
        gr.Markdown('<em style="color: #94a3b8;">Paste an error or describe the problem. Get a plain-English explanation and fix.</em>', show_label=False)
        gr.Markdown('</div>', show_label=False)

    with gr.Tab("🔧 Fix an error"):
        with gr.Row():
            with gr.Column(scale=1, min_width=300):
                gr.Markdown("**Paste your error or log:**")
                question = gr.Textbox(
                    placeholder="e.g., Failed to find memory cgroup, exec format error, x509 certificate issue...",
                    lines=8,
                    show_label=False,
                )
                button = gr.Button("🚀 Explain and fix", variant="primary", size="lg", scale=0)
                gr.Markdown("**Examples:**")
                gr.Examples(EXAMPLES, inputs=question, label="")

            with gr.Column(scale=1, min_width=300):
                gr.Markdown("**Solution:**")
                output = gr.Markdown(
                    value="_Your answer will appear here..._",
                    show_label=False,
                )

        button.click(
            ask,
            inputs=question,
            outputs=output,
            show_progress="hidden",
        )

    with gr.Tab("✅ Ready check"):
        gr.Markdown(
            "**Device setup checklist**\n\n"
            "Tick what is already done on your device to see your readiness score."
        )
        boxes = gr.CheckboxGroup(list(CHECKS), label="Setup steps completed", show_label=True)
        result = gr.Markdown(checklist([]), show_label=False)
        boxes.change(checklist, inputs=boxes, outputs=result)

    # Footer
    gr.Markdown(
        '<div class="footer-container">'
        "Built by <strong>Gunjan Kotak</strong> • "
        '<a href="https://github.com/kotak-Gunjan/ClusterWhisper" target="_blank">GitHub</a> • '
        '<a href="https://gunjankotak.com" target="_blank">Portfolio</a><br>'
        '<em style="color: #94a3b8;">Community tool, not affiliated with the K3s project.</em>'
        '</div>',
        show_label=False,
    )

if __name__ == "__main__":
    # Render and other hosts set PORT. Locally it defaults to 7860.
    demo.launch(server_name="0.0.0.0", server_port=int(os.getenv("PORT", "7860")))
