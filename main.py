import asyncio
import os
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardRemove, FSInputFile
import yt_dlp

# --- SOZLAMALAR ---
# Tokeningizni quyidagi qo'shtirnoq ichiga yozing:
API_TOKEN = '7611311025:AAH6vS6MXB5YZEWNWxWYMWw4aw==' 
ADMIN_ID = 5666755106  # Bu sizning ID raqamingiz bo'lishi kerak
# Majburiy obuna kanali (Agar kerak bo'lmasa, shunchaki bo'sh qoldiring)
REQUIRED_CHANNEL = "" 

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    # O'sha 6 ta xalaqit berayotgan tugmani yo'q qilish
    await message.answer(
        f"Assalomu alaykum, {message.from_user.full_name}!\n\n"
        "🤖 Men orqali Instagram, TikTok va YouTube'dan video yuklashingiz mumkin.\n"
        "🔗 Menga shunchaki havola (link) yuboring!",
        reply_markup=ReplyKeyboardRemove()
    )

@dp.message(F.text.contains("http"))
async def handle_links(message: types.Message):
    msg = await message.answer("⏳ Yuklanmoqda, iltimos kuting...")
    link = message.text

    # Yuklash sozlamalari (yt-dlp)
    ydl_opts = {
        'format': 'best',
        'outtmpl': 'downloads/%(title)s.%(ext)s',
        'noplaylist': True,
        'quiet': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Video haqida ma'lumot olish va yuklash
            info = ydl.extract_info(link, download=True)
            filename = ydl.prepare_filename(info)
            
            # Videoni yuborish
            video = FSInputFile(filename)
            await message.answer_video(video, caption="Tayyor! ✅\n@qoshiq_yuklaaa_bot")
            
            # Serverdan o'chirish (joy tejash uchun)
            os.remove(filename)
            await msg.delete()
    except Exception as e:
        await msg.edit_text(f"❌ Xatolik! Havola xato yoki video yopiq.\n(Instagram uchun ba'zida qayta urinib ko'ring)")

async def main():
    # Yuklanmalar uchun papka yaratish
    if not os.path.exists('downloads'):
        os.makedirs('downloads')
    print("Bot muvaffaqiyatli ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())