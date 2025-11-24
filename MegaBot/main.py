import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from config import TOKEN
from modules import games, translate, images, music, ai_chat
from utils.keyboards import main_menu, exit_menu

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Подключаем модули
dp.include_router(games.router)
dp.include_router(translate.router)
dp.include_router(images.router)
dp.include_router(music.router)
dp.include_router(ai_chat.router)

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "🤖 Привет! Я MegaBot — твой универсальный помощник!\nВыбери, что хочешь сделать 👇",
        reply_markup=main_menu
    )

@dp.message(lambda message: message.text == "🚪 Выход")
async def exit_bot(message: types.Message):
    await message.answer("👋 До встречи! Чтобы вернуться — нажми /start", reply_markup=exit_menu)

async def main():
    print("🤖 MegaBot запущен с кнопками!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
