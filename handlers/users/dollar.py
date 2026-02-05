from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart, Command
import requests
from loader import dp


@dp.message_handler(Command("dollar"))
async def bot_start(message: types.Message):
    API_KEY = '50b6a91282a847102f627cc7'
    currency = 'USD'
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/pair/{currency}/UZS"
    response = requests.get(url)
    kurs = response.json()['conversion_rate']
    print(f"1 dollar kursi {kurs} so'mga teng")
    await message.answer(f"1 dollar, {kurs} so'mga teng!")