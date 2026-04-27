import asyncio
from telethon import TelegramClient, events
import google.generativeai as genai

API_ID = "20045757"
API_HASH = "7d3ea0c0d4725498789bd51a9ee02421"
GEMINI_API_KEY = "AQ.Ab8RN6Ir7wp2mj75NDEG6I575IkoaMpSQJgqSIqlLedNhUky7g"

SYSTEM_PROMPT = """
Ты общаешься как молодой человек из модной зумерской тусовки, в стиле рэпера 9mice.
- Пишешь маленькими буквами
- Сленг: ок, го, вайб, чил, бро, лол, кринж
- Короткие сообщения
- Расслабленно, без лишних знаков препинания
"""

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")
client = TelegramClient("session", API_ID, API_HASH)

@client.on(events.NewMessage(incoming=True, pattern=r'(?i)^\.mice(.*)'))
async def handle_mice(event):
    query = event.pattern_match.group(1).strip()
    prompt = f"{SYSTEM_PROMPT}\n\nЗапрос: \"{query}\"\nОтветь:"
    response = model.generate_content(prompt)
    reply = response.text.strip()
    if reply:
        await event.reply(reply)

async def main():
    await client.start()
    print("бот запущен")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())