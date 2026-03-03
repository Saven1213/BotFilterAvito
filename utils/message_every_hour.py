from utils.notify_sender import main_chat
from aiogram import Bot
async def message_every_hour(bot: Bot):
    

    text = ("""
👋 Привет! Хочешь получать больше актуальных объявлений?

📍 <b>Настрой нужный город</b> в нашем боте и получай подборку именно под твои критерии!

🔍 Больше объявлений → больше выгодных предложений

👇 Переходи и настраивай:
👉 @AvitoParserApple_bot
""")

    await bot.send_message(chat_id=main_chat, text=text)