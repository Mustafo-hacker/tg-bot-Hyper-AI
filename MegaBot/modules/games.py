from aiogram import Router, types, F
from aiogram.filters import Command
from utils.keyboards import games_menu, main_menu
import random

router = Router()

# Сохраняем текущее число для каждого пользователя
active_games = {}

@router.message(F.text == "🎮 Игры")
async def open_games(message: types.Message):
    await message.answer("🎮 Выбери игру:", reply_markup=games_menu)

# ---------- 🎯 УГАДАЙ ЧИСЛО ----------
@router.message(F.text == "🎯 Угадай число")
async def start_guess(message: types.Message):
    number = random.randint(1, 10)
    active_games[message.from_user.id] = number
    await message.answer("🔢 Я загадал число от 1 до 10. Попробуй угадать!")

@router.message(F.text.regexp(r"^\d+$"))
async def handle_guess(message: types.Message):
    user_id = message.from_user.id

    if user_id not in active_games:
        await message.answer("❗ Сначала начни игру через 🎯 Угадай число", reply_markup=games_menu)
        return

    try:
        guess = int(message.text)
        secret = active_games[user_id]
    except ValueError:
        await message.answer("Введите число от 1 до 10.")
        return

    if guess < secret:
        await message.answer("🔼 Моё число больше!")
    elif guess > secret:
        await message.answer("🔽 Моё число меньше!")
    else:
        await message.answer(f"🎉 Поздравляю! Ты угадал число {secret}!", reply_markup=games_menu)
        del active_games[user_id]  # завершили игру

# ---------- ✊ КАМЕНЬ-НОЖНИЦЫ-БУМАГА ----------
@router.message(F.text == "✊ Камень-ножницы-бумага")
async def start_rps(message: types.Message):
    buttons = [
        [types.KeyboardButton(text="🪨 Камень"), 
         types.KeyboardButton(text="✂️ Ножницы"), 
         types.KeyboardButton(text="📄 Бумага")],
        [types.KeyboardButton(text="⬅️ Назад в меню")]
    ]
    markup = types.ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
    await message.answer("Выбери свой ход:", reply_markup=markup)

@router.message(F.text.in_(["🪨 Камень", "✂️ Ножницы", "📄 Бумага"]))
async def play_rps(message: types.Message):
    user_choice = message.text
    bot_choice = random.choice(["🪨 Камень", "✂️ Ножницы", "📄 Бумага"])

    if user_choice == bot_choice:
        result = "🤝 Ничья!"
    elif (
        (user_choice == "🪨 Камень" and bot_choice == "✂️ Ножницы") or
        (user_choice == "✂️ Ножницы" and bot_choice == "📄 Бумага") or
        (user_choice == "📄 Бумага" and bot_choice == "🪨 Камень")
    ):
        result = "🎉 Ты победил!"
    else:
        result = "😢 Я выиграл!"

    await message.answer(
        f"Ты выбрал: {user_choice}\nЯ выбрал: {bot_choice}\n\n{result}",
        reply_markup=games_menu
    )

# ---------- НАЗАД В МЕНЮ ----------
@router.message(F.text == "⬅️ Назад в меню")
async def back_to_menu(message: types.Message):
    await message.answer("📋 Главное меню:", reply_markup=main_menu)
