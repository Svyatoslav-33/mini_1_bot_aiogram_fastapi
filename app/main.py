import asyncio
import logging
import os
from contextlib import asynccontextmanager, suppress

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from dotenv import load_dotenv
from fastapi import FastAPI, Request

from app.bot.handlers import router as bot_router

load_dotenv()
logger = logging.getLogger(__name__)
bot_token = os.getenv("BOT_TOKEN", "").strip()


@asynccontextmanager
async def lifespan(app: FastAPI):
    bot = None
    bot_task = None

    if bot_token:
        bot = Bot(
            token=bot_token,
            default=DefaultBotProperties(parse_mode=ParseMode.HTML),
        )
        dispatcher = Dispatcher()
        dispatcher.include_router(bot_router)
        bot_task = asyncio.create_task(
            dispatcher.start_polling(bot, close_bot_session=False)
        )
        app.state.bot_enabled = True
        logger.info("Telegram bot polling started")
    else:
        app.state.bot_enabled = False
        logger.info("BOT_TOKEN is not set; starting the API without Telegram polling")

    try:
        yield
    finally:
        if bot_task is not None:
            bot_task.cancel()
            with suppress(asyncio.CancelledError):
                await bot_task
        if bot is not None:
            await bot.session.close()


app = FastAPI(
    title="Mini Telegram Bot API",
    description="A small FastAPI service with an optional Aiogram Telegram bot.",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/", tags=["health"])
async def root() -> dict[str, str]:
    return {"name": "Mini Telegram Bot API", "docs": "/docs"}


@app.get("/health", tags=["health"])
async def health(request: Request) -> dict[str, str | bool]:
    return {
        "status": "ok",
        "telegram_bot_enabled": getattr(request.app.state, "bot_enabled", False),
    }
