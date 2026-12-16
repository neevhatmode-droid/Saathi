# Saathi

An AI agent that keeps elderly parents on track with their medicines and doctor visits, and alerts the family on WhatsApp when a dose is missed.

Built for the AI agents hackathon, 26-27 Dec 2026 (Open Innovation track).

## Status

Setup only. All app code will be written during the event on 26-27 Dec.

## Plan

- Build plan: https://claude.ai/artifact/AvtM6RxG13gZSeZrj5o5ZK
- Pre-event setup guide: https://claude.ai/artifact/KJ5FGopJLPVA7KHPZSeaEA
- Workspace plan: https://claude.ai/artifact/VkA1jH25oGeyji3izyz6vw

## Folders

| Folder | What goes there |
|---|---|
| `backend/` | FastAPI app, Claude agent, tools, scheduler, SQLite |
| `dashboard/` | Next.js family dashboard |
| `demo/` | Prescription photo, test scripts, backup video |
| `docs/` | Architecture image, slides |
| `secrets/` | Google service account JSON (git-ignored, create locally) |

Every file in `backend/` is a stub with TODOs for now.

## Local setup

```bash
cp .env.example .env          # then fill in keys
mkdir -p secrets              # put google-service-account.json here
cd backend && python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## MVP

1. Prescription photo to schedule (Claude vision)
2. Medicine reminders on WhatsApp
3. Missed-dose escalation to family
4. Doctor appointment booking + Google Calendar
5. Family dashboard

## Stack

Claude Sonnet 5.5 (Anthropic API), Twilio WhatsApp Sandbox, Python + FastAPI, APScheduler, SQLite, Google Calendar API, Next.js dashboard, Render + Vercel.

## Keys

Copy `.env.example` to `.env` and fill in your keys. Never commit `.env` or the Google service account JSON.
