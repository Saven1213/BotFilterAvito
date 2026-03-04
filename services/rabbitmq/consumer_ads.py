import asyncio
import aio_pika
import json
from loguru import logger
from aiogram import Bot
from utils.notify_sender import send_message_chat
import json



RABBIT_HOST = "localhost"
QUEUE_NAME = "ads_queue"

async def start_async_consumer(bot: Bot):
    logger.info("RabbitMQ consumer starting...")

    try:
        connection = await aio_pika.connect_robust(f"amqp://admin:admin@{RABBIT_HOST}/")

        async with connection:
            channel = await connection.channel()
            await channel.set_qos(prefetch_count=1)
            queue = await channel.declare_queue(QUEUE_NAME, durable=True)
 
            logger.info("RabbitMQ connected. Waiting for messages...")

            async with queue.iterator() as queue_iter:
                async for message in queue_iter:
                    async with message.process():
                        try:
                            ad = json.loads(message.body)
                            # logger.info(f"Received ad: {ad}")

                            await process_ad(ad, bot)

                        except Exception as e:
                            logger.exception(f"Error processing ad: {e}")

    except Exception as e:
        logger.exception(f"RabbitMQ connection crashed: {e}")

async def process_ad(ad: dict, bot: Bot):
    # print(json.dumps(ad, indent=4, ensure_ascii=False))


    await send_message_chat(ad=ad, bot=bot)