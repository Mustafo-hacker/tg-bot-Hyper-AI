from aiogram import Router, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from utils.keyboards import main_menu
from deep_translator import GoogleTranslator

router = Router()

# user_id -> выбранный язык для одноразового перевода
user_lang = {}

btn_ru = KeyboardButton(text="🇷🇺 На русский")
btn_en = KeyboardButton(text="🇬🇧 На английский")
btn_back = KeyboardButton(text="⬅️ Назад в меню")

lang_menu = ReplyKeyboardMarkup(
    keyboard=[[btn_ru, btn_en], [btn_back]],
    resize_keyboard=True
)

ignored_buttons = [
    "🎵 Музыка","🖼 Картинки","🤖 AI Чат","🎮 Игры",
    "🌍 Перевод","🚪 Выход","🇷🇺 На русский","🇬🇧 На английский",
    "⬅️ Назад в меню"
]

@router.message(lambda m: m.text == "🌍 Перевод")
async def ask_language(message: types.Message):
    await message.answer("🌐 Выбери язык перевода:", reply_markup=lang_menu)

@router.message(lambda m: m.text in ["🇷🇺 На русский", "🇬🇧 На английский", "⬅️ Назад в меню"])
async def choose_language(message: types.Message):
    if message.text == "⬅️ Назад в меню":
        user_lang.pop(message.from_user.id, None)
        await message.answer("Возврат в главное меню", reply_markup=main_menu)
        return

    if message.text == "🇷🇺 На русский":
        user_lang[message.from_user.id] = "ru"
        await message.answer("✅ Выбран русский язык\n📝 Напишите слово или фразу для перевода")
    else:
        user_lang[message.from_user.id] = "en"
        await message.answer("✅ Выбран английский язык\n📝 Напишите слово или фразу для перевода")

@router.message(lambda m: True)
async def translate_text(message: types.Message):
    if message.text in ignored_buttons:
        return

    lang = user_lang.get(message.from_user.id)
    if not lang:
        await message.answer("⚠️ Пожалуйста, выберите команду", reply_markup=main_menu)
        return

    try:
        translated = GoogleTranslator(target=lang).translate(message.text)

        response = (
            f"✨ <b>Перевод завершён!</b> ✨\n\n"
            f"📌 <b>Оригинал:</b>\n{message.text}\n\n"
            f"💫 <b>Перевод:</b>\n{translated}\n\n"
            f"━━━━━━━━━━━━━━"
        )
        await message.answer(response, parse_mode="HTML", reply_markup=main_menu)

        user_lang.pop(message.from_user.id, None)
    except Exception as e:
        await message.answer(f"❌ Ошибка перевода: {e}", reply_markup=main_menu)
