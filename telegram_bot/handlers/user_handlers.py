from aiogram import types
from aiogram.filters import CommandStart

from app.core.config import WEB_APP_URL
from telegram_bot.bot_main import dp


@dp.message(CommandStart())
async def command_start_handler(message: types.Message) -> None:
    """Обрабатывает команду /start и отправляет кнопку для запуска Mini App."""

    # URL для кнопки Web App должен совпадать с тем, что вы настроили
    web_app_info = types.WebAppInfo(url=WEB_APP_URL)

    keyboard = types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="🚀 Запустить Mini App", web_app=web_app_info)]
    ])

    await message.answer(
        "Нажмите на кнопку ниже, чтобы запустить Telegram Mini App!",
        reply_markup=keyboard
    )