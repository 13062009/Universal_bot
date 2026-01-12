import asyncio
import logging
import sys

from aiogram import Dispatcher, Bot, F
from aiogram.filters import CommandStart
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton

from weather import weather_router
from youtubedown import router

BOT_TOKEN= "8469432592:AAG63iSmxxPRbdeMB-fAptJq39ZTXuFpQf8"

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

main_menu =ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Ob-havo")],
        [KeyboardButton(text="Video Yuklab olish")],
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def salom(message:Message):
    await message.answer("Assalomu alaykum", reply_markup=main_menu)

async def main():
    logging.basicConfig(level=logging.INFO)
    dp.include_router(weather_router)
    dp.include_router(router)
    await dp.start_polling(bot)

asyncio.run(main())