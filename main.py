import asyncio
import logging

from aiogram.client.default import DefaultBotProperties
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from services.rabbitmq.consumer_ads import start_async_consumer
from db.database import create_db



from aiogram import Bot, Dispatcher

import os

from dotenv import load_dotenv
from handlers import handlers




load_dotenv()

TOKEN = str(os.getenv("BOT_TOKEN"))

# scheduler = AsyncIOScheduler(timezone='Europe/Moscow')



bot = Bot(
    token=TOKEN,
    default=DefaultBotProperties(parse_mode='html')
)

dp = Dispatcher()


async def main():
    await bot.delete_webhook(drop_pending_updates=True)

    
    await create_db()

    # dp.include_router(test_router)

    # scheduler.add_job(check_messages, 'interval', seconds=10, args=[bot])
    # scheduler.add_job(push_ad, 'interval', hours=1, args=[bot])

    # scheduler.start()

    dp.include_router(handlers.router)

    consumer_task = asyncio.create_task(
        start_async_consumer(bot=bot)
    )

    try:
        await dp.start_polling(bot)
    finally:
        consumer_task.cancel()
        await bot.session.close()
        await asyncio.sleep(0.1)











if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())