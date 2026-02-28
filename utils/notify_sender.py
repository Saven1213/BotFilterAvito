from aiogram import Bot
import os
from dotenv import load_dotenv

load_dotenv()


main_chat = int(os.getenv("MAIN_CHAT"))


message_counter = 0

async def send_message_chat(bot: Bot, ad):
    print("SENDING MESSAGE")
    global message_counter
    message_counter += 1

    if message_counter % 1 > 0:
            return

    message = (
    f"🔔 <b>НОВОЕ ОБЪЯВЛЕНИЕ!</b>\n"
    f"{'━' * 25}\n\n"
    f"📱 <b>{ad['title']}</b>\n\n"
    f"💰 <b>Цена:</b> <code>{ad['price']} ₽</code>\n"
    f"📉 <b>НИЖЕ РЫНКА НА {ad['below_market_percent']}%</b>\n"
    f"📍 <b>Где:</b> {ad['location'] if ad['location'] else 'Не указано'}\n"
    f"📋 <b>Описание:</b>\n<blockquote>{ad['description'][:200]}...</blockquote>\n\n"
    f"{'━' * 25}\n"
    f"🔗 <a href='{ad['url']}'>➡️ ПЕРЕЙТИ К ОБЪЯВЛЕНИЮ ⬅️</a>"
    )

    await bot.send_message(
        chat_id=main_chat,
        text=message
    )