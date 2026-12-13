# Mini Telegram Bot + FastAPI

A small Python starter that runs a Telegram bot and an HTTP health API in one service. The bot uses Aiogram 3; the API uses FastAPI and exposes interactive OpenAPI docs.

**Keywords:** Telegram bot Python, Aiogram 3, FastAPI health API, async Python starter, beginner bot project.

## Features

- `/start` and `/help` Telegram commands.
- `GET /` service information and `GET /health` readiness endpoint.
- Runs the HTTP API even when no bot token is configured.
- No database, chat history, or user data is stored.

## Requirements

- Python 3.11 or newer.
- A Telegram bot token from [@BotFather](https://t.me/BotFather) to enable Telegram polling. The API can run without one.

## Setup

```bash
git clone https://github.com/Svyatoslav-33/mini_1_bot_aiogram_fastapi.git
cd mini_1_bot_aiogram_fastapi
python -m venv .venv
```

Activate the virtual environment (`source .venv/bin/activate` on Linux/macOS, or `.venv\Scripts\Activate.ps1` in PowerShell), then install:

```bash
python -m pip install -r requirements.txt
```

To run the bot, copy `.env.example` to `.env` and set `BOT_TOKEN`:

```bash
# Linux or macOS
cp .env.example .env

# Windows PowerShell
Copy-Item .env.example .env
```

Edit `.env` in a local editor and add your token. Avoid placing real tokens in shell commands or Git.

Never commit a real token. Start the service:

```bash
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000/docs> for API documentation and <http://127.0.0.1:8000/health> for the health check.

## Tests

```bash
python -m pip install -r requirements-dev.txt
pytest
```

## Русский

Небольшой учебный проект на Python: Telegram-бот на Aiogram 3 и HTTP API на FastAPI. Команды бота — `/start` и `/help`; API предоставляет `/health` и документацию `/docs`. Без переменной `BOT_TOKEN` запускается только API. База данных и сохранение переписки не используются.
