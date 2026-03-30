import asyncio
from aiogram import Bot, Dispatcher
from handlers import handlers_router
from defauld_btn import defauld_btn_router

API_TOKEN = "8639993516:AAGa256nZVSG28LkYFIDQikGhlztbEaeGlI"

dp = Dispatcher()
bot = Bot(token=API_TOKEN)

async def main():
    dp.include_router(handlers_router)
    dp.include_router(defauld_btn_router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    print("Bot is starting...")
    asyncio.run(main())
