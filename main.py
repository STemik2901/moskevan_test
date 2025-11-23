import asyncio
from multiprocessing import Process

from app.core.config import BOT_TOKEN, logger
from web_server import start_web_server
from telegram_bot.bot_handlers import start_bot

if __name__ == "__main__":
    if BOT_TOKEN == "8296423279:AAH_IZ3eWnsSHPADXsas4iP_iYEafpMXL4o":
        logger.error("!!! ОШИБКА: Пожалуйста, замените BOT_TOKEN на токен вашего бота в файле config.py !!!")
    else:
        # Для одновременного запуска веб-сервера и бота мы используем многопроцессорность.

        # 1. Запуск веб-сервера в отдельном процессе
        web_process = Process(target=start_web_server)
        web_process.start()

        # 2. Запуск бота в основном процессе
        try:
            asyncio.run(start_bot())
        except (KeyboardInterrupt, SystemExit):
            logger.info("Бот остановлен.")
        finally:
            # Остановка веб-сервера
            web_process.terminate()
            web_process.join()
            logger.info("Веб-сервер остановлен.")