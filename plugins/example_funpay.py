from plugins.base_plugin import BasePlugin

class ExampleFunPayPlugin(BasePlugin):
    name = "example_funpay"
    description = "Пример плагина для FunPay"
    
    async def execute(self, **kwargs) -> str:
        # Здесь ваша логика для FunPay
        return "Пример плагина FunPay выполнен успешно!\n\nЗамените этот код своей логикой."