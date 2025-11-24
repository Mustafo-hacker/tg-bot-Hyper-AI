from aiogram import Router, types
from utils.keyboards import main_menu

router = Router()

@router.message(lambda m: m.text == "🤖 AI Чат")
async def start_chat(message: types.Message):
    await message.answer("🤖 Привет! Напиши мне что-нибудь, и я отвечу.", reply_markup=main_menu)

@router.message(lambda m: True)
async def ai_reply(message: types.Message):
    if message.text in ["🎵 Музыка", "🖼 Картинки", "🎮 Игры", "🌍 Перевод", "🤖 AI Чат", "🚪 Выход"]:
        return
    await message.answer(f"🤖 Я получил сообщение: {message.text}", reply_markup=main_menu)
