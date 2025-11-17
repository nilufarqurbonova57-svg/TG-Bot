from aiogram.types import ReplyKeyboardMarkup,KeyboardButton


menu_btn = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Sherik kerak"),KeyboardButton(text="Ish joyi kerak")],
        [KeyboardButton(text="Hodim kerak"),KeyboardButton(text="Ustoz kerak")],
        [KeyboardButton(text="Shogird kerak")]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

tekshir_btn = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Ha"), KeyboardButton(text="Yoq")]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)