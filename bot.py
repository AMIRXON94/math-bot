from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio

# ===== TOKENNI BU YERGA YOZ =====
TELEGRAM_TOKEN = "8238502860:AAGOXuCRU1v1YC9b7zP-h2Fjf4vY-UZSvWA"
# ================================

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

# /start komandasi
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "Salom! Men matematik botman 🤖\n"
        "Mengа misol yoki ifoda yubor, men uni hisoblab beraman.\n\n"
        "Masalan:\n"
        "`12 * (4 + 3)`\n"
        "`25 / 5 + 2 ** 3`",
        parse_mode="Markdown"
    )

# Matematika ifodalarini hisoblash
@dp.message()
async def calc_handler(message: types.Message):
    expr = message.text
    try:
        # Faqat raqam, + - * / ** ( ) belgilarini ishlatamiz
        safe_expr = "".join(ch for ch in expr if ch in "0123456789+-*/(). ")
        result = eval(safe_expr)
        await message.answer(f"✅ Natija: `{result}`", parse_mode="Markdown")
    except Exception:
        await message.answer("❌ Xato ifoda! Iltimos, to‘g‘ri matematik ifoda kiriting.")

# Botni ishga tushirish
async def main():
    print("🤖 Matematik bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
