from typing import Optional, Tuple
from datetime import datetime
from sqlalchemy.future import select

from app.db.database import get_session
from app.models.models import Balance


async def get_user_balance(user_id: str) -> Optional[float]:
    """Получает текущий баланс пользователя."""
    try:
        async with get_session() as session:
            # Используем синтаксис SQLAlchemy 2.0 select
            statement = select(Balance.balance).where(Balance.user_id == user_id)
            balance = await session.scalar(statement)
            # Возвращаем баланс или 0.0, если запись не найдена
            return balance if balance is not None else 0.0
    except Exception as e:
        print(f"❌ DB CRUD: Ошибка при получении баланса для {user_id}: {e}")
        return None


async def update_user_balance(user_id: str, amount_usd: float) -> Tuple[bool, str]:
    """Обновляет баланс пользователя или создает новую запись."""
    try:
        async with get_session() as session:
            # 1. Поиск существующей записи
            result = await session.execute(select(Balance).filter(Balance.user_id == user_id))
            balance_record = result.scalars().first()

            if balance_record:
                # 2. Обновление существующей записи
                balance_record.balance += amount_usd
                balance_record.last_topup = datetime.now()
            else:
                # 3. Создание новой записи
                new_balance = Balance(
                    user_id=user_id,
                    balance=amount_usd,
                    last_topup=datetime.now()
                )
                session.add(new_balance)

            # 4. Коммит
            await session.commit()
            print(f"✅ DB CRUD: Баланс {user_id} обновлен на {amount_usd:.2f} USDT.")
            return True, "Баланс успешно обновлен."
    except Exception as e:
        print(f"❌ DB CRUD: Ошибка при обновлении/вставке баланса: {e}")
        return False, str(e)
