from pydantic import BaseModel, Field


class CreateInvoiceRequest(BaseModel):
    """Схема для запроса от фронтенда на создание счета."""
    user_id: str = Field(..., description="Идентификатор пользователя Telegram Mini App.")
    amount: float = Field(..., gt=0, description="Сумма пополнения в USDT (должна быть больше 0).")
