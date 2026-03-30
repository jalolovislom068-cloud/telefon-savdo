from aiogram.types import Message
from aiogram import Router
from aiogram.filters import Command
from defauld_btn import menu

ADMIN_ID = 8560459628
handlers_router = Router()

@handlers_router.message(Command("start"))
async def start_handler(message: Message):
    await message.reply("assalomu alaykum, botga xush kelibsiz!", reply_markup=menu)
    # Admin ga xabar yuborish
    username_text = f"@{message.from_user.username}" if message.from_user.username else "username yok"
    await message.bot.send_message(ADMIN_ID, f"👤 {username_text} ({message.from_user.id}) botingizga start tugmasini bosdi")

@handlers_router.message(Command("help", "yordam"))
async def help_handler(message: Message):
    await message.reply("bu bot sizga yordam berish uchun yaratilgan!")

@handlers_router.message(Command("lang" , "til"))
async def lang_handler(message: Message):
    await message.reply("tilni tanlang: /uzbek yoki /english")
