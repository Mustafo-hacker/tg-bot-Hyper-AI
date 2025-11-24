from aiogram import Router, types
from utils.keyboards import main_menu

router = Router()
active_music_users = set()  # id пользователей в режиме музыки

sample_music = {
    "song1": ["https://vk.com/audio/song1", "https://vk.com/audio/song1_alt"],
    "song2": ["https://vk.com/audio/song2", "https://vk.com/audio/song2_alt"],
    "song3": ["https://vk.com/audio/song3"]
}

ignored_buttons = ["🎵 Музыка","🖼 Картинки","🤖 AI Чат","🎮 Игры","🌍 Перевод","🚪 Выход"]

@router.message(lambda m: m.text == "🎵 Музыка")
async def ask_music(message: types.Message):
    active_music_users.add(message.from_user.id)
    await message.answer("🎵 Напиши название песни, а я пришлю несколько вариантов.", reply_markup=main_menu)

@router.message(lambda m: True)
async def send_music(message: types.Message):
    if message.from_user.id not in active_music_users:
        return
    if message.text in ignored_buttons:
        active_music_users.discard(message.from_user.id)
        return

    song_name = message.text.lower()
    links = sample_music.get(song_name)

    if links:
        response = "🎵 Вот несколько вариантов для вашей песни:\n\n"
        for i, link in enumerate(links, 1):
            response += f"{i}. {link}\n"
        await message.answer(response, reply_markup=main_menu)
    else:
        await message.answer("❌ Песня не найдена. Попробуй другое название.", reply_markup=main_menu)

    active_music_users.discard(message.from_user.id)  # выходим из режима после ответа
