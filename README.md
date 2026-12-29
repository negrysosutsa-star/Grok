# FunPay Automation Bot

Telegram-бот для тестирования плагинов автоматизации FunPay

## Быстрый старт

### 1. Форкните репозиторий
Нажмите "Fork" в правом верхнем углу

### 2. Получите токен бота
1. Откройте [@BotFather](https://t.me/BotFather) в Telegram
2. Отправьте `/newbot`
3. Следуйте инструкциям
4. Скопируйте токен

### 3. Настройте переменные окружения
В GitHub: Settings → Secrets and variables → Actions → New repository secret

Добавьте:
- `BOT_TOKEN` - токен вашего бота
- `FUNPAY_TOKEN` - токен FunPay (опционально)

### 4. Запустите бота
```bash
# Клонируйте репозиторий
git clone https://github.com/YOUR_USERNAME/funpay-bot.git
cd funpay-bot

# Установите зависимости
pip install -r requirements.txt

# Запустите бота
python bot.py
```

## Добавление плагинов

1. Создайте файл в папке `plugins/`
2. Наследуйтесь от `BasePlugin`
3. Реализуйте метод `execute()`
4. Перезапустите бота

### Пример плагина:
```python
from plugins.base_plugin import BasePlugin

class MyPlugin(BasePlugin):
    name = "my_plugin"
    description = "Описание плагина"
    
    async def execute(self, **kwargs) -> str:
        # Ваша логика здесь
        return "Результат выполнения"
```

## Структура проекта