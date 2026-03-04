from db.crud.user import get_user, get_users
from aiogram import Bot
from db.crud.user_settings import get_settings
import re

def get_storage_from_title(title: str) -> int | None:
    match = re.search(r'(\d+)\s?ГБ', title, re.IGNORECASE)
    if match:
        return int(match.group(1))
    return None

def price_in_range(price: int, price_range: str) -> bool:
    try:
        low, high = map(int, price_range.split(' - '))
        return low <= price <= high
    except Exception:
        return False

async def sort_message_users(bot: Bot, ad: dict):
    users = await get_users()

    
    auth_users = [u for u in users if u.sub_days >= 1]

    ad_storage = get_storage_from_title(ad.get("title", ""))
    ad_price = ad.get("price", 0)
    model = ad.get("title", "").split(",")[0].strip()
    ad_percent = ad.get("below_market_percent", 0)
    city = ad.get("city", "")

    for user in auth_users:
        settings_list = await get_settings(user.tg_id)
        if not settings_list:
            continue

        for setting in settings_list:
            if setting.item != model:
                continue

            if setting.storage != ad_storage:
                continue

            if not price_in_range(ad_price, setting.price_range):
                continue
            
            if city != setting.city:
                continue
            if ad_percent:
                if setting.percent_market < ad_percent:
                    continue
            
            text = (
                f"🔥 Найдено подходящее объявление!\n\n"
                f"📱 {model}\n"
                f"💾 Память: {ad_storage or 'не указано'} ГБ\n"
                f"💰 Цена: {ad_price} ₽\n"
                f"📉 Ниже рынка: {ad_percent}%\n"
                f"📍 Город: {city}\n\n"
                f"🔗 Ссылка:\n{ad.get('url')}"
            )
            
            await bot.send_message(user.tg_id, text=text)

            

        