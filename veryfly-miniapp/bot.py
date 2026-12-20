"""VeryFly: мінімальний Telegram-бот, що відкриває Mini App.
Запуск:  pip install -r requirements.txt
         BOT_TOKEN=... WEBAPP_URL=https://your-host/index.html python bot.py
Не перевірено в роботі: перед використанням запустіть і протестуйте."""
import asyncio, os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup,
                           MenuButtonWebApp, Message, WebAppInfo)

TOKEN = os.environ["BOT_TOKEN"]      # токен від @BotFather, не зберігайте його в коді чи на сайті
URL = os.environ["WEBAPP_URL"]       # HTTPS-адреса, де лежить index.html

bot = Bot(TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(m: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="Відкрити VeryFly", web_app=WebAppInfo(url=URL))
    ]])
    await m.answer(
        "VeryFly допомагає перевірити вживану техніку перед покупкою: "
        "кроки, ризики, ціна й підсумок. Натисніть кнопку нижче.",
        reply_markup=kb,
    )


async def main():
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="VeryFly", web_app=WebAppInfo(url=URL))
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
