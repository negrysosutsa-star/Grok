import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import Message
from plugins.base_plugin import PluginManager
from config import BOT_TOKEN

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
plugin_manager = PluginManager()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "🤖 FunPay Automation Bot\n\n"
        "Доступные команды:\n"
        "/plugins - Список плагинов\n"
        "/test <plugin_name> - Тест плагина\n"
        "/reload - Перезагрузить плагины\n"
        "/help - Помощь"
    )

@dp.message(Command("plugins"))
async def cmd_plugins(message: Message):
    plugins = plugin_manager.list_plugins()
    if not plugins:
        await message.answer("❌ Нет загруженных плагинов")
        return
    
    text = "📋 Загруженные плагины:\n\n"
    for name, plugin in plugins.items():
        status = "✅" if plugin.enabled else "❌"
        text += f"{status} {name}\n   {plugin.description}\n\n"
    
    await message.answer(text)

@dp.message(Command("test"))
async def cmd_test(message: Message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.answer("⚠️ Использование: /test <plugin_name>")
        return
    
    plugin_name = args[1].strip()
    plugin = plugin_manager.get_plugin(plugin_name)
    
    if not plugin:
        await message.answer(f"❌ Плагин '{plugin_name}' не найден\n\nДоступные: {', '.join(plugin_manager.list_plugins().keys())}")
        return
    
    await message.answer(f"🔄 Запуск теста '{plugin_name}'...")
    
    try:
        result = await plugin.execute()
        await message.answer(f"✅ Тест завершен!\n\nРезультат:\n{result}")
    except Exception as e:
        await message.answer(f"❌ Ошибка:\n{str(e)}")

@dp.message(Command("reload"))
async def cmd_reload(message: Message):
    await message.answer("🔄 Перезагрузка плагинов...")
    plugin_manager.load_plugins()
    await message.answer(f"✅ Загружено {len(plugin_manager.list_plugins())} плагинов")

@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "📖 Помощь\n\n"
        "Команды:\n"
        "/start - Запуск\n"
        "/plugins - Список плагинов\n"
        "/test <name> - Тест плагина\n"
        "/reload - Перезагрузить плагины\n"
        "/help - Эта справка\n\n"
        "Добавляйте плагины в папку plugins/"
    )

async def main():
    plugin_manager.load_plugins()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())