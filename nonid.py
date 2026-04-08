import asyncio
import os # Добавлен импорт os для работы с файлами
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import FSInputFile # Добавлен импорт для отправки локальных файлов

# Вставьте ваш токен, полученный у @BotFather
TOKEN = "8694359106:AAEjfPPhfUI-76sFe755thia19mAAdenyoY"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Имя файла картинки, который должен лежать рядом с кодом
IMAGE_FILE_NAME = "logo.jpg"

def get_reg_date(user_id: int) -> str:
    """
    Примерная логика определения даты регистрации по ID.
    Диапазоны для 2024-2025 годов.
    """
    if user_id > 6000000000:
        return "2024–2025"
    elif user_id > 5000000000:
        return "2022–2023"
    else:
        return "Ранее 2022"

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    user = message.from_user
    
    # Формируем данные
    full_name = user.full_name
    user_id = user.id
    # Преобразуем @username в username.t.me
    if user.username:
        username_link = f"{user.username}.t.me"
    else:
        username_link = "отсутствует"
        
    reg_date = get_reg_date(user_id)

    # Собираем текст сообщения (теперь это будет ПОДПИСЬ К ФОТО)
    caption = (
        f"📊 **Информация об аккаунте:**\n\n"
        f"👤 **Имя:** {full_name}\n"
        f"🆔 **ID:** `{user_id}`\n"
        f"🌐 **Username:** {username_link}\n"
        f"📅 **Дата регистрации:** {reg_date}"
    )

    # --- НОВАЯ ЛОГИКА ОПРАВКИ КАРТИНКИ ---
    
    # Проверяем, существует ли файл картинки
    if os.path.exists(IMAGE_FILE_NAME):
        # Если файл есть, создаем объект фото
        photo = FSInputFile(IMAGE_FILE_NAME)
        # Отправляем фото с подписью
        await message.answer_photo(photo, caption=caption, parse_mode="Markdown")
    else:
        # Если файла нет, выводим ошибку в консоль и отправляем только текст
        print(f"Ошибка: Файл {IMAGE_FILE_NAME} не найден. Проверьте путь.")
        await message.answer(f"{caption}\n\n⚠️ Внимание: Изображение не найдено!", parse_mode="Markdown")

async def main():
    print("Юрасик Лох!!!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

