import asyncio
from aiogram import Bot, Dispatcher
from app.core.config import BOT_TOKEN, logger


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


async def start_bot():
    """Запускает aiogram бота."""
    logger.info("Запуск Telegram бота (polling)...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(start_bot())
