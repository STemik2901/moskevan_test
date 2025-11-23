import logging
from aiogram.enums import ParseMode


BOT_TOKEN = "8296423279:AAH_IZ3eWnsSHPADXsas4iP_iYEafpMXL4o"
CRYPTO_BOT_API_KEY = '489783:AA5kQV57QZpNoAgikmPvOKDLbexhoZMVyjr'

# URL, на котором будет работать ваш веб-сервер (должен быть публичным, например, ngrok или домен)
# В Telegram BotFather вы должны указать этот URL в настройках Web App.
WEB_APP_URL = "https://fastapi-stemik.amvera.io/webapp"
WEB_SERVER_PORT = 8000
WEB_SERVER_HOST = "0.0.0.0"

# --- ЛОГИРОВАНИЕ ---
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


POSTGRES_DSN = 'postgresql+asyncpg://user:password@localhost:5432/my_crypto_app_db'

BACKEND_PUBLIC_URL = "https://fastapi-stemik.amvera.io"
MINI_APP_PATH = "crypto_topup_tma.html"