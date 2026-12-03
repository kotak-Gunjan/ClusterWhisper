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
    "no space left on device",
]

EMPTY_ANSWER = (
    "👋 **Hi! Stuck with a K3s problem?**\n\n"
    "Paste an error message or log lines on the left, or pick an example, "
    "then click **Explain and fix**.\n\n"
    "You'll get what is happening, the likely cause and the commands to fix it."
)


def matched_notes(question: str) -> str:
    """Explain which notes the search picked, to show how the RAG step works."""
    matches = kb.search(question)
    if not matches:
        return "No notes matched closely, so the answer suggests which logs to collect."
    rows = "\n".join(
        f"| {score:.0%} | {n.title} |" for n, score in matches
    )
    return (
        "ClusterWhisper searched its knowledge base and passed these notes to the AI model. "
        "The AI is told to answer only from them.\n\n"
        "| Match | Note |\n|---|---|\n" + rows
    )


def ask(question: str):
    if not question or not question.strip():
        return "Please paste an error message or describe the problem.", ""
    return answer(question, kb, backends), matched_notes(question)


def clear():
    return "", EMPTY_ANSWER, ""


theme = gr.themes.Soft(
    primary_hue="blue",
    secondary_hue="slate",
    neutral_hue="slate",
    radius_size="lg",
    font=[gr.themes.GoogleFont("Inter"), "system-ui", "sans-serif"],
    font_mono=[gr.themes.GoogleFont("JetBrains Mono"), "ui-monospace", "monospace"],
)

CSS = """
.gradio-container { max-width: 1150px !important; margin: auto; }
#cw-header { text-align: center; padding: 1.25rem 0 0.75rem; animation: cw-fade-up 0.7s ease-out both; }
#cw-header .cw-logo {
    display: inline-block; font-size: 3rem; line-height: 1;
    animation: cw-float 3s ease-in-out infinite;
}
#cw-header .cw-logo:hover { animation: cw-wiggle 0.6s ease-in-out; }
#cw-header h1 {
    font-size: 2.3rem; font-weight: 800; margin: 0.3rem 0 0;
    background: linear-gradient(90deg, #1d4ed8, #0ea5e9, #6366f1, #1d4ed8);
    background-size: 300% 100%;
    -webkit-background-clip: text; background-clip: text; color: transparent;
    animation: cw-shimmer 8s linear infinite;
}
#cw-steps { display: flex; justify-content: center; gap: 0.6rem; flex-wrap: wrap; margin: 0.9rem 0 0.2rem;
            animation: cw-fade-up 0.7s ease-out 0.2s both; }
#cw-steps span {
    background: var(--block-background-fill); border: 1px solid var(--border-color-primary);
    border-radius: 999px; padding: 0.3rem 0.85rem; font-size: 0.88rem; color: var(--body-text-color);
}
@keyframes cw-float { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-6px); } }
@keyframes cw-wiggle { 0%, 100% { transform: rotate(0); } 25% { transform: rotate(-15deg); } 75% { transform: rotate(15deg); } }
@keyframes cw-shimmer { 0% { background-position: 0% 50%; } 100% { background-position: 300% 50%; } }
@keyframes cw-fade-up { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
@media (prefers-reduced-motion: reduce) {
    #cw-header, #cw-header .cw-logo, #cw-header h1, #cw-steps { animation: none !important; }
}
#cw-header .tagline { font-size: 1.05rem; color: var(--body-text-color); margin: 0.35rem 0 0; }
.cw-card {
    background: var(--block-background-fill); border: 1px solid var(--border-color-primary); border-radius: 14px;
    padding: 1rem 1.1rem; box-shadow: 0 2px 10px rgba(15, 23, 42, 0.06);
}
.cw-label { font-weight: 600; color: var(--body-text-color); font-size: 0.95rem; margin-bottom: 0.35rem; }
#cw-input textarea {
    font-family: 'JetBrains Mono', ui-monospace, monospace !important;
    font-size: 0.9rem !important; line-height: 1.5 !important;
    background: #0f172a !important; color: #e2e8f0 !important;
    border: 1px solid #1e293b !important; border-radius: 12px !important;
    padding: 0.9rem 1rem !important;
}
#cw-input textarea::placeholder { color: #64748b !important; }
#cw-input textarea:focus { border-color: #3b82f6 !important; box-shadow: 0 0 0 3px rgba(59,130,246,0.25) !important; }
#cw-output { min-height: 340px; }
#cw-output pre { border-radius: 10px; }
#cw-footer { text-align: center; color: #64748b; font-size: 0.9rem; padding: 1.25rem 0 0.5rem;
             border-top: 1px solid var(--border-color-primary); margin-top: 1.5rem; }
#cw-footer a { color: #2563eb; text-decoration: none; }
#cw-footer a:hover { text-decoration: underline; }
"""

with gr.Blocks(title="ClusterWhisper") as demo:
    gr.HTML(
        '<div id="cw-header">'
        '<div class="cw-logo" aria-hidden="true">🛠️</div>'
        "<h1>ClusterWhisper</h1>"
        '<p class="tagline">AI troubleshooting help for K3s on edge devices and Raspberry Pi</p>'
        '<div id="cw-steps"><span>① Paste your error</span><span>② Click Explain and fix</span>'
        "<span>③ Get the cause and commands</span></div>"
        "</div>"
    )

    with gr.Tab("🔧 Fix an error"):
        with gr.Row(equal_height=False):
            with gr.Column(scale=1, min_width=320, elem_classes="cw-card"):
                gr.HTML('<div class="cw-label">Your error or log lines</div>')
                question = gr.Textbox(
                    placeholder="$ sudo journalctl -u k3s\n...paste the error here...",
                    lines=10,
                    max_lines=20,
                    show_label=False,
                    elem_id="cw-input",
                )
                with gr.Row():
                    clear_btn = gr.Button("Clear", variant="secondary")
                    button = gr.Button("🚀 Explain and fix", variant="primary")
                gr.Examples(EXAMPLES, inputs=question, label="Try an example")

            with gr.Column(scale=1, min_width=320, elem_classes="cw-card"):
                gr.HTML('<div class="cw-label">Solution</div>')
                output = gr.Markdown(EMPTY_ANSWER, elem_id="cw-output")
                with gr.Accordion("🔍 How ClusterWhisper found this", open=False):
                    details = gr.Markdown()

        button.click(ask, inputs=question, outputs=[output, details])
        question.submit(ask, inputs=question, outputs=[output, details])
        clear_btn.click(clear, outputs=[question, output, details])

    with gr.Tab("✅ Setup checklist"):
        with gr.Column(elem_classes="cw-card"):
            gr.HTML('<div class="cw-label">Is your device ready for K3s?</div>')
            gr.Markdown("Tick what is already done on your device to see your readiness score.")
            boxes = gr.CheckboxGroup(list(CHECKS), show_label=False)
            result = gr.Markdown(checklist([]))
            boxes.change(checklist, inputs=boxes, outputs=result)

    gr.HTML(
        '<div id="cw-footer">'
        "Built by <strong>Gunjan Kotak</strong> · "
        '<a href="https://github.com/kotak-Gunjan/ClusterWhisper" target="_blank">GitHub</a> · '
        '<a href="https://kotak-gunjan.github.io" target="_blank">Portfolio</a> · '
        '<a href="https://www.linkedin.com/in/gunjan-kotak" target="_blank">LinkedIn</a><br>'
        "<em>Community tool, not affiliated with the K3s project. "
        "Answers are AI-generated, so check commands before running them.</em>"
        "</div>"
    )

if __name__ == "__main__":
    # Render and other hosts set PORT. Locally it defaults to 7860.
    # Gradio 6 takes theme and css in launch(), not in gr.Blocks().
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
        theme=theme,
        css=CSS,
    )
