from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn
from app.core.config import logger, WEB_SERVER_HOST, WEB_SERVER_PORT, MINI_APP_HTML

# --- FASTAPI ВЕБ-СЕРВЕР ---
app = FastAPI(title="Telegram Mini App Server")


# Маршрут для обслуживания Mini App
@app.get("/webapp", response_class=HTMLResponse)
async def serve_mini_app():
    """Отправляет HTML-код для встраивания в Telegram Mini App."""
    logger.info("Web App HTML requested.")
    return MINI_APP_HTML


def start_web_server():
    """Запускает FastAPI сервер."""
    logger.info(f"Запуск веб-сервера на http://{WEB_SERVER_HOST}:{WEB_SERVER_PORT}")
    try:
        # Используем uvicorn для запуска FastAPI приложения
        uvicorn.run(app, host=WEB_SERVER_HOST, port=WEB_SERVER_PORT, log_level="info")
    except Exception as e:
        logger.error(f"Критическая ошибка при запуске Uvicorn: {e}")
