from typing import AsyncGenerator
from contextlib import asynccontextmanager

from sqlalchemy import AsyncAdaptedQueuePool
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.future import select

from app.core.config import POSTGRES_DSN
from app.models.models import Base, Balance  # Импортируем DeclarativeBase и модель

# Глобальные объекты SQLAlchemy
engine = create_async_engine(
    POSTGRES_DSN,
    poolclass=AsyncAdaptedQueuePool,
    pool_size=10,         # сколько соединений держим открытыми
    max_overflow=20,      # сколько можно создать дополнительно при пике
    echo=True
)
SessionFactory = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def init_pool():
    """Инициализирует асинхронный движок SQLAlchemy и создает таблицы."""
    try:
        # Создание таблиц (если не существуют)
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

        print("✅ DB: SQLAlchemy Engine и таблицы успешно созданы.")
    except Exception as e:
        print(f"❌ DB: Критическая ошибка инициализации ORM: {e}")


async def close_pool():
    """Закрывает движок SQLAlchemy."""
    if engine:
        await engine.dispose()
        print("✅ DB: SQLAlchemy Engine закрыт.")


@asynccontextmanager
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Предоставляет асинхронную сессию для выполнения ORM-запросов."""
    if not SessionFactory:
        raise RuntimeError("DB Session Factory не инициализирована.")

    async with SessionFactory() as session:
        try:
            yield session
        except Exception:
            # Выполняем rollback при любой ошибке
            await session.rollback()
            raise
        finally:
            await session.close()
