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

    settings = await get_user_settings(tg_id)

    if not settings:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="Выбрать модель", callback_data="enter_model"),
                ],
                [
                    InlineKeyboardButton(text="Мои настройки", callback_data="my_settings"),
                ],
                [
                    InlineKeyboardButton(text="В главное меню", callback_data="main")
                ]
            ]
        )
        await callback.message.edit_text("Выберите действие", reply_markup=keyboard)

    else:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="Добавить модель", callback_data="enter_model"),
                ],
                [
                    InlineKeyboardButton(text="Мои настройки", callback_data="my_settings"),
                ],
                [
                    InlineKeyboardButton(text="В главное меню", callback_data="main")
                ]
            ]
        )

        text = 'Сейчас в настройках: \n\n'

        for setting in settings:
            text += f'{setting.model}:{setting.state} искать варианты на {setting.percent_market} % ниже рынка\n'



        await callback.message.edit_text(text=text, reply_markup=keyboard)


@router.callback_query(F.data == "enter_model")
async def enter_model(callback: CallbackQuery):
    tg_id = callback.from_user.id
    user = await get_user(tg_id)

    keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        # iPhone SE
        [
            InlineKeyboardButton(text="iPhone SE (2020)", callback_data="iphone_se_2020"),
        ],
        [
            InlineKeyboardButton(text="iPhone SE (2022)", callback_data="iphone_se_2022"),
        ],

        [
            InlineKeyboardButton(text="iPhone X", callback_data="iphone_10"),
        ]
        
        # iPhone 11 series
        [
            InlineKeyboardButton(text="iPhone 11", callback_data="iphone_11"),
        ],
        [
            InlineKeyboardButton(text="iPhone 11 Pro", callback_data="iphone_11_pro"),
        ],
        [
            InlineKeyboardButton(text="iPhone 11 Pro Max", callback_data="iphone_11_pro_max"),
        ],
        
        # iPhone 12 series
        [
            InlineKeyboardButton(text="iPhone 12 mini", callback_data="iphone_12_mini"),
        ],
        [
            InlineKeyboardButton(text="iPhone 12", callback_data="iphone_12"),
        ],
        [
            InlineKeyboardButton(text="iPhone 12 Pro", callback_data="iphone_12_pro"),
        ],
        [
            InlineKeyboardButton(text="iPhone 12 Pro Max", callback_data="iphone_12_pro_max"),
        ],
        
        # iPhone 13 series
        [
            InlineKeyboardButton(text="iPhone 13 mini", callback_data="iphone_13_mini"),
        ],
        [
            InlineKeyboardButton(text="iPhone 13", callback_data="iphone_13"),
        ],
        [
            InlineKeyboardButton(text="iPhone 13 Pro", callback_data="iphone_13_pro"),
        ],
        [
            InlineKeyboardButton(text="iPhone 13 Pro Max", callback_data="iphone_13_pro_max"),
        ],
        
        # iPhone 14 series
        [
            InlineKeyboardButton(text="iPhone 14", callback_data="iphone_14"),
        ],
        [
            InlineKeyboardButton(text="iPhone 14 Plus", callback_data="iphone_14_plus"),
        ],
        [
            InlineKeyboardButton(text="iPhone 14 Pro", callback_data="iphone_14_pro"),
        ],
        [
            InlineKeyboardButton(text="iPhone 14 Pro Max", callback_data="iphone_14_pro_max"),
        ],
        
        # iPhone 15 series
        [
            InlineKeyboardButton(text="iPhone 15", callback_data="iphone_15"),
        ],
        [
            InlineKeyboardButton(text="iPhone 15 Plus", callback_data="iphone_15_plus"),
        ],
        [
            InlineKeyboardButton(text="iPhone 15 Pro", callback_data="iphone_15_pro"),
        ],
        [
            InlineKeyboardButton(text="iPhone 15 Pro Max", callback_data="iphone_15_pro_max"),
        ],
        
        # iPhone 16 series (2024)
        [
            InlineKeyboardButton(text="iPhone 16", callback_data="iphone_16"),
        ],
        [
            InlineKeyboardButton(text="iPhone 16 Plus", callback_data="iphone_16_plus"),
        ],
        [
            InlineKeyboardButton(text="iPhone 16 Pro", callback_data="iphone_16_pro"),
        ],
        [
            InlineKeyboardButton(text="iPhone 16 Pro Max", callback_data="iphone_16_pro_max"),
        ],
    ]
)

    await callback.message.edit_text("Выберите модель", reply_markup=keyboard)

# @router.callback_query