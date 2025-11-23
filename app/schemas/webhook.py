from pydantic import BaseModel, Field


class WebhookPayload(BaseModel):
    """Схема для данных, отправленных криптопроцессором через webhook."""
    invoice_id: str = Field(..., description="Идентификатор счета.")
    status: str = Field(..., description="Статус оплаты (ожидаем 'paid').")
    amount: float = Field(..., gt=0, description="Сумма, которая была фактически оплачена.")
    # ID пользователя, извлеченный из 'payload' счета.
    user_id: str = Field(..., description="ID пользователя, извлеченный из 'payload' счета.")
