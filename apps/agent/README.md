# JustiMobile Agent (`apps/agent`)

Python agent service built with the **Google Antigravity SDK** (`google-antigravity`).

## Setup

1. Install dependencies with `uv`:
   ```powershell
   cd apps/agent
   uv sync
   ```
2. Configure your Google AI Studio API key:
   - Create an API key at https://aistudio.google.com/app/api-keys
   - Copy `.env.example` to `.env` and fill in `GEMINI_API_KEY` (or export `GEMINI_API_KEY` in your shell).

## Run

```powershell
cd apps/agent
uv run python main.py "Hello from JustiMobile!"
```
