---
title: ClusterWhisper
emoji: 🛠️
colorFrom: indigo
colorTo: green
sdk: gradio
app_file: app.py
pinned: false
license: mit
short_description: Troubleshooting help for K3s on edge devices and Raspberry Pi
---

# ClusterWhisper

Troubleshooting help for K3s on edge devices and Raspberry Pi.

Paste an error message or log lines and get a plain-English explanation, the likely cause and the commands to fix it, with links to the official documentation. A **Ready check** tab gives a setup checklist for a new device.

_Community tool, not affiliated with the K3s project._

## How it works

1. **Knowledge base:** short troubleshooting notes in `knowledge/`, written from real problems and the official docs.
2. **Search:** the error is matched against the notes (TF-IDF search).
3. **Answer:** the best notes are passed to an open model on Hugging Face, which writes a short, structured answer. It is told to use only those notes, which keeps answers grounded.
4. **No model configured?** The app still works and shows the closest note directly.

```
error text -> search notes -> top 3 notes + question -> AI model -> answer + sources
```

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export HF_TOKEN=hf_xxx        # optional, enables AI answers
python app.py                 # opens http://127.0.0.1:7860
pytest -q                     # run tests
```

## Deploy

- **Hugging Face Space:** create a Gradio Space called `ClusterWhisper`, add `HF_TOKEN` as a Space secret.
- **Automatic deploys:** in the GitHub repo, add secret `HF_TOKEN` and variable `HF_USERNAME`. Every push to `main` runs tests and then updates the Space.

## Add a new problem

Create `knowledge/<short-name>.md`:

```markdown
---
title: Short description of the problem
tags: comma, separated, keywords
source: https://link-to-official-docs
---
## Symptoms
## Cause
## Fix
```

Then add a test case in `tests/test_clusterwhisper.py`.

## Roadmap

- [ ] More notes from real edge deployments (aim for 20+)
- [ ] Switch search to sentence embeddings and compare results with TF-IDF
- [ ] Upload a log file instead of pasting
- [ ] Evaluation set: questions with expected notes, tracked in CI
