import os
import importlib
from typing import Dict, Optional

class BasePlugin:
    """Базовый класс для плагинов FunPay"""
    
    name: str = "base_plugin"
    description: str = "Базовый плагин"
    enabled: bool = True
    
    async def execute(self, **kwargs) -> str:
        """Основной метод плагина"""
        raise NotImplementedError("Метод execute() должен быть реализован")
    
    async def on_load(self):
        """Вызывается при загрузке плагина"""
        pass
    
    async def on_unload(self):
        """Вызывается при выгрузке плагина"""
        pass

class PluginManager:
    """Менеджер плагинов"""
    
    def __init__(self):
        self.plugins: Dict[str, BasePlugin] = {}
    
    def load_plugins(self):
        """Загрузка всех плагинов"""
        self.plugins.clear()
        plugins_dir = os.path.dirname(__file__)
        
        for filename in os.listdir(plugins_dir):
            if filename.endswith('.py') and filename not in ['__init__.py', 'base_plugin.py']:
                module_name = filename[:-3]
                try:
                    module = importlib.import_module(f'plugins.{module_name}')
                    
                    for attr_name in dir(module):
                        attr = getattr(module, attr_name)
                        if (isinstance(attr, type) and 
                            issubclass(attr, BasePlugin) and 
                            attr != BasePlugin):
                            
                            plugin_instance = attr()
                            self.plugins[plugin_instance.name] = plugin_instance
                            print(f"✅ Загружен: {plugin_instance.name}")
                            
                except Exception as e:
                    print(f"❌ Ошибка {module_name}: {e}")
    
    def list_plugins(self) -> Dict[str, BasePlugin]:
        return self.plugins
    
    def get_plugin(self, name: str) -> Optional[BasePlugin]:
        return self.plugins.get(name)