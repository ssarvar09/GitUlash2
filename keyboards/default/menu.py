from aiogram import types

menu = types.ReplyKeyboardMarkup(
    keyboard= [
    [
        types.KeyboardButton(text="Kurslar"),
        types.KeyboardButton(text="Boglanish")
    ],
],
    resize_keyboard=True,

)