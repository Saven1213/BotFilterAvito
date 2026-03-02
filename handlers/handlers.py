from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
from db.crud.user import get_user, add_user
from db.crud.user_settings import get_user_settings

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    tg_id = message.from_user.id
    user = await get_user(tg_id)
    
    if not user:
        await add_user(tg_id)
    
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Запустить парсинг", callback_data="start_parsing"),
                InlineKeyboardButton(text="Поддержка", callback_data="support")
            ]
        ]
    )
    
    await message.answer("Добро пожаловать в бот парсинга объявлений Avito!", reply_markup=keyboard)

@router.callback_query(F.data == "main")
async def main(callback: CallbackQuery):
    tg_id = callback.message.from_user.id
    user = await get_user(tg_id)
    
    if not user:
        await add_user(tg_id)
    
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Запустить парсинг", callback_data="start_parsing"),
                InlineKeyboardButton(text="Поддержка", callback_data="support")
            ]
        ]
    )
    
    await callback.message.edit_text("Добро пожаловать в бот парсинга объявлений Avito!", reply_markup=keyboard)

@router.callback_query(F.data == "start_parsing")
async def start_parsing(callback: CallbackQuery):
    tg_id = callback.from_user.id

    keyboard_pay = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text='Оплатить подписку', callback_data="pay_subscribe"),
                InlineKeyboardButton(text="Отмена", callback_data="main")
            ]
        ]
    )

    user = await get_user(tg_id)

    if user.sub_days <= 0:
        await callback.message.edit_text("Для начала нужно оплатить подписку!", reply_markup=keyboard_pay)
        return
    
    

    user_settings = await get_user_settings(tg_id)

    if not user_settings:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="Настройки", callback_data="settings_parser"),
                    InlineKeyboardButton(text="В главное меню", callback_data="main")
                ]
            ]
        )
        await callback.message.edit_text("Для начала нужно настроить парсер", reply_markup=keyboard)

    else:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="Начать парсинг", callback_data="enable_parsing")
                ],
                [
                    InlineKeyboardButton(text="Настройки", callback_data="settings_parser")
                    
                ],
                [
                    InlineKeyboardButton(text="В главное меню", callback_data="main")
                ]
            ]
        )

        await callback.message.edit_text("Выберите действие", reply_markup=keyboard)

@router.callback_query(F.data == "settings_parser")
async def settings_parser(callback: CallbackQuery):
    tg_id = callback.from_user.id

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Выбрать модель", callback_data="enter_model"),
                InlineKeyboardButton(text="Выбрать город", callback_data="enter_city"),
            ],
            [
                InlineKeyboardButton(text="В главное меню", callback_data="main")
            ]
        ]
    )


