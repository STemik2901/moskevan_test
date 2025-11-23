from datetime import datetime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Float, DateTime


# Базовый класс для декларативных моделей SQLAlchemy
class Base(DeclarativeBase):
    pass


class Balance(Base):
    """
    Модель баланса пользователя, соответствует таблице 'balances' в PostgreSQL.
    """
    __tablename__ = "balances"

    # ID счета, первичный ключ. Используем ID пользователя Telegram.
    user_id: Mapped[str] = mapped_column(String(255), primary_key=True)
    # Текущий баланс в USDT
    balance: Mapped[float] = mapped_column(Float, default=0.0)
    # Время последнего пополнения
    last_topup: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    def __repr__(self) -> str:
        return f"Balance(user_id={self.user_id!r}, balance={self.balance:.2f})"
