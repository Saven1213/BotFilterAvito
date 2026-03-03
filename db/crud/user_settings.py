from db.models import User, UserSettings
from db.database import async_session
from sqlalchemy import select


async def get_user_settings(user_id: int):
    async with async_session() as session:
        result = await session.execute(select(UserSettings).where(UserSettings.tg_id == user_id))
        
        settings = result.scalars().all()
        return settings