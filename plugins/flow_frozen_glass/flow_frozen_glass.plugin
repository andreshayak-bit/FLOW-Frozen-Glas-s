from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Header, Text

__id__ = "flow_frozen_glass"
__name__ = "FLOW Frozen Glass"
__description__ = "Frozen-glass appearance foundation for AyuGram Android."
__author__ = "andreshayak-bit"
__version__ = "0.3.2"
__icon__ = "exteraPlugins/1"
__sdk_version__ = ">=1.4.6.4"
__category__ = ["appearance"]


class FlowFrozenGlassPlugin(BasePlugin):
    """Minimal recovery build: only static settings rows, no hooks or callbacks."""

    def on_plugin_load(self):
        self.logger.info("FLOW Frozen Glass 0.3.2 loaded")

    def on_plugin_unload(self):
        self.logger.info("FLOW Frozen Glass unloaded")

    def create_settings(self) -> List[Any]:
        return [
            Header(text="FLOW Frozen Glass"),
            Text(
                text="Восстановительная версия 0.3.2",
                subtext="Проверка отображения меню настроек. Хуки отключены.",
            ),
            Header(text="Frozen Glass"),
            Text(
                text="Тёмный графит • ледяное стекло • холодные голубые акценты",
                subtext="Это пока концепция. Нативный интерфейс чата ещё не изменён.",
            ),
            Text(
                text="Статус",
                subtext="Минимальная сборка без переключателей, callbacks и Xposed hooks.",
            ),
        ]
