import json
from aiocryptopay import AioCryptoPay, Networks

from app.core.config import CRYPTO_BOT_API_KEY


class CryptoPayClient:
    """
    Класс для управления клиентом Crypto Pay и создания счетов.
    Используется паттерн Singleton для инициализации клиента.
    """

    _instance: AioCryptoPay = None

    @classmethod
    def get_client(cls) -> AioCryptoPay:
        """Получает или инициализирует singleton-экземпляр CryptoPay."""
        if cls._instance is None:
            if CRYPTO_BOT_API_KEY == "YOUR_REAL_CRYPTO_BOT_TOKEN_HERE":
                raise ValueError("Crypto Pay API ключ не установлен в .env")
            cls._instance = AioCryptoPay(token=CRYPTO_BOT_API_KEY, network=Networks.MAIN_NET)
            print("✅ Service: CryptoPay клиент инициализирован.")
        return cls._instance

    @classmethod
    async def create_invoice(cls, user_id: str, amount: float):
        """Создает счет Crypto Pay и возвращает информацию для фронтенда."""
        client = cls.get_client()

        try:
            invoice = await client.create_invoice(
                currency_type='fiat',
                fiat='USD',
                amount=amount,
                accepted_assets='USDT, TON, SOL, BTC, ETH, BNB, USDC',
                description=f"Пополнение баланса для пользователя {user_id}",
                # Payload необходим, чтобы Webhook знал, кому зачислить средства
                payload=json.dumps({"user_id": user_id, "type": "topup"})
            )

            return {
                "success": True,
                "invoice_id": invoice.invoice_id,
                "amount_crypto": f"{invoice.amount:.2f}",
                "currency": invoice.asset,
                "pay_url": invoice.pay_url,
                "user_id": user_id
            }

        except Exception as e:
            print(f"❌ Service: Неизвестная ошибка при создании счета: {e}")

    @classmethod
    async def close_client(cls):
        """Закрывает сессию CryptoPay клиента при завершении работы."""
        if cls._instance:
            await cls._instance.close()
            cls._instance = None
            print("✅ Service: CryptoPay клиент закрыт.")
