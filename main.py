from aiogram import Bot, Dispatcher, types, F
import asyncio
from token_b import TOKEN


bot = Bot(token=TOKEN)
dp = Dispatcher()

# Хэндлер для текстовых сообщений
@dp.message(F.text)
async def echo_message(message: types.Message):
    await message.answer(message.text)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())