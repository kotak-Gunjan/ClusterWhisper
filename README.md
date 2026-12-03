# 🛠️ ClusterWhisper

**AI troubleshooting help for K3s on edge devices and Raspberry Pi.**

[![CI](https://github.com/kotak-Gunjan/ClusterWhisper/actions/workflows/ci.yml/badge.svg)](https://github.com/kotak-Gunjan/ClusterWhisper/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Gradio](https://img.shields.io/badge/Gradio-app-orange)
![License](https://img.shields.io/badge/License-MIT-green)

**Live demo:** _coming soon on Hugging Face Spaces_

Paste an error message or log lines and get:
- a plain-English explanation
- the likely cause
- the commands to fix it
- links to the official documentation

A **Ready check** tab gives a setup checklist for a new device.

_Community tool, not affiliated with the K3s project._

## Why ClusterWhisper

- **No setup:** works in the browser, nothing to install
- **No cluster access needed:** you paste logs, so credentials never leave your device
- **Edge focused:** covers the problems that come up on Raspberry Pi and small clusters, such as memory cgroups, ARM images and VPN networking

## How it works

```
error text -> search notes -> top 3 notes + question -> AI model -> answer + sources
```

1. **Knowledge base:** short troubleshooting notes in `knowledge/`, written from real problems and the official docs
2. **Search:** the error is matched against the notes (TF-IDF search)
3. **Answer:** the best notes are passed to an open model on Hugging Face, which writes a short, structured answer using only those notes
4. **No model configured:** the app still works and shows the closest note directly

## Tech stack

Python · Gradio · scikit-learn · Hugging Face Inference · GitHub Actions · Hugging Face Spaces

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export HF_TOKEN=hf_xxx        # optional, enables AI answers
python app.py                 # opens http://127.0.0.1:7860
pytest -q                     # run tests
```

## Deployment

Every push to `main` runs the tests in GitHub Actions and then deploys to Hugging Face Spaces. The Space settings live in `hf/space-header.md` and are added to the README only for the Space.

Setup: add secret `HF_TOKEN` and variable `HF_USERNAME` in the GitHub repo, and `HF_TOKEN` as a secret in the Space.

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
- [ ] Local helper that collects safe, read-only diagnostics
- [ ] Evaluation set: questions with expected notes, tracked in CI
