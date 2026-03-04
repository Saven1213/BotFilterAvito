from db.models import User
from db.database import async_session
from sqlalchemy import select


async def get_user(user_id: int):
    async with async_session() as session:
        result = await session.execute(select(User).where(User.tg_id == user_id))
        
        user = result.scalar_one_or_none()
        return user
    
async def add_user(user_id: int):
    async with async_session() as session:
        user = User(tg_id=user_id, sub_days=0)
        session.add(user)
        await session.commit()

async def get_users():
    async with async_session() as session:
        result = await session.execute(select(User))

        users = result.scalars().all()
        return users