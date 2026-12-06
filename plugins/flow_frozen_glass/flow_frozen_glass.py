from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Header, Switch, Text

__id__ = "flow_frozen_glass"
__name__ = "FLOW Frozen Glass"
__description__ = "Frozen-glass appearance foundation for AyuGram Android."
__author__ = "andreshayak-bit"
__version__ = "0.3.1"
__icon__ = "exteraPlugins/1"
__sdk_version__ = ">=1.4.6.4"
__category__ = ["appearance"]


class FlowFrozenGlassPlugin(BasePlugin):
    """Safe diagnostic build. No native hooks are installed."""

    def on_plugin_load(self):
        self._hook_api_available = callable(getattr(self, "hook_method", None))
        self.logger.info(
            "FLOW Frozen Glass %s loaded; standard Xposed hook API available: %s",
            __version__,
            self._hook_api_available,
        )

    def on_plugin_unload(self):
        self.logger.info("FLOW Frozen Glass unloaded")

    def _on_preview_toggle(self, enabled: bool):
        self.set_setting("preview_enabled", enabled)

    def create_settings(self) -> List[Any]:
        preview_enabled = self.get_setting("preview_enabled", False)
        hook_api = getattr(self, "_hook_api_available", None)
        if hook_api is True:
            status = "Стандартный Xposed API доступен. Точка подключения ещё не установлена."
        elif hook_api is False:
            status = "Стандартный Xposed API недоступен."
        else:
            status = "Проверка API ещё не выполнена."
        return [
            Header(text="FLOW Frozen Glass"),
            Text(
                text="Безопасная диагностика 0.3.1",
                subtext="Исправлена ошибка импорта. Эта версия не устанавливает хуки и не меняет интерфейс.",
            ),
            Header(text="Совместимость"),
            Text(text="Python SDK 1.4.6.4", subtext=status),
            Header(text="Подготовка оформления"),
            Switch(
                key="preview_enabled",
                text="Подготовить визуальный слой",
                subtext="Сохраняет настройку. Нативное оформление пока не включено.",
                default=preview_enabled,
                on_change=self._on_preview_toggle,
            ),
            Text(
                text="Стиль",
                subtext="Тёмный графит • ледяное стекло • холодные голубые акценты",
            ),
        ]
