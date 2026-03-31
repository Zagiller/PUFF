from aiogram import Bot, Dispatcher, types
from aiogram.types import WebAppInfo, ReplyKeyboardMarkup, KeyboardButton
import asyncio

TOKEN = "8699946714:AAFxa9fqpCNcFz3x_RN19C2ZaIeGh6GCapo"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def start(message: types.Message):
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(
                text="🛒 Открыть магазин",
                web_app=WebAppInfo(url="https://ТВОЙ-САЙТ/index.html")
            )]
        ],
        resize_keyboard=True
    )
    await message.answer("Открой магазин 👇", reply_markup=keyboard)

@dp.message()
async def handle_data(message: types.Message):
    await message.answer(f"📦 Новый заказ:\n{message.text}")

async def main():
    await dp.start_polling(bot)

asyncio.run(main())