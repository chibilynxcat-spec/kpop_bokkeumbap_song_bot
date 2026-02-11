import asyncio
import random
import os
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
from yandex_music import Client
from apscheduler.schedulers.asyncio import AsyncIOScheduler

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
YANDEX_TOKEN = os.getenv("YANDEX_TOKEN")
PLAYLIST_ID = "243564af-145f-69f2-934a-0677558863d9"

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()
ym_client = Client(YANDEX_TOKEN).init()

USER_CHAT_ID = None


def get_random_track():
    playlist = ym_client.playlists(PLAYLIST_ID)
    tracks = playlist.tracks
    track = random.choice(tracks).track

    title = track.title
    artists = ", ".join(artist.name for artist in track.artists)

    return f"🎵 Песня дня:\n\n{artists} — {title}"


@dp.message(Command("start"))
async def start_handler(message: Message):
    global USER_CHAT_ID
    USER_CHAT_ID = message.chat.id
    await message.answer("Готово! Я буду присылать тебе песню каждый день 🎶")


async def send_daily_song():
    if USER_CHAT_ID:
        track_text = get_random_track()
        await bot.send_message(USER_CHAT_ID, track_text)


async def main():
    scheduler = AsyncIOScheduler()
    scheduler.add_job(send_daily_song, "cron", hour=10)
    scheduler.start()

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
