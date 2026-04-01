---
title: Email Triage OpenEnv
emoji: 📧
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
tags:
  - openenv
  - reinforcement-learning
  - email-triage
  - nlp
---

# Email Triage OpenEnv

An RL environment where an AI agent triages incoming emails by classifying
them into: **urgent, normal, spam, support, billing, or feedback**.

Built for the Meta PyTorch OpenEnv Hackathon x Scaler School of Technology.

## Environment Description

The agent reads each email (subject, body, sender) and must classify it
correctly. Missing urgent emails incurs a high penalty (-2.0), while
correct classifications earn +1.0 reward.

## Action Space

| Action | Description |
|--------|-------------|
| urgent | Needs immediate attention |
| normal | Routine communication |
| spam | Unsolicited/phishing email |
| support | User needs product help |
| billing | Payment/invoice related |
| feedback | User opinions/suggestions |

## Observation Space

| Field | Type | Description |
|-------|------|-------------|
| subject | text | Email subject line |
| body | text | Email body content |
| sender | text | Sender email address |
| step | int | Current step number |
| total_steps | int | Total steps in episode |

## Tasks

| Task | Difficulty | Emails | Description |
|------|-----------|--------|-------------|
| easy_triage | Easy | 10 | Obvious classifications |
| medium_triage | Medium | 20 | Mixed with edge cases |
| hard_triage | Hard | 30 | Misleading keywords |

## Baseline Scores

| Task | Score | Accuracy |
|------|-------|----------|
| easy_triage | 1.000 | 100.0% |
| medium_triage | 0.950 | 95.0% |
| hard_triage | 0.983 | 93.3% |

## Setup
```bash
pip install -r requirements.txt
python main.py
```

## API Endpoints

- `POST /reset` — Start new episode
- `POST /step` — Take action `{"category": "urgent"}`
- `GET /state` — Get current state
- `GET /health` — Health check
- `GET /docs` — Interactive API docs

## Environment Variables

- `API_BASE_URL` — LLM API endpoint
- `MODEL_NAME` — Model identifier
- `OPENAI_API_KEY` / `HF_TOKEN` — API credentials