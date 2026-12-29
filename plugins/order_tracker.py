from plugins.base_plugin import BasePlugin

class OrderTrackerPlugin(BasePlugin):
    name = "order_tracker"
    description = "Отслеживание заказов"
    
    async def execute(self, **kwargs) -> str:
        # Логика отслеживания заказов
        return "Отслеживание заказов активно"