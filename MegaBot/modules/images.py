from aiogram import Router, types
from utils.keyboards import main_menu
import random

router = Router()

sample_images = [
    "https://picsum.photos/200/300",
    "https://picsum.photos/300/300",
    "https://picsum.photos/400/300"
]

@router.message(lambda m: m.text == "🖼 Картинки")
async def send_image(message: types.Message):
    img_url = random.choice(sample_images)
    await message.answer_photo(photo=img_url, caption="Вот твоя картинка!", reply_markup=main_menu)
