from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Header, Switch, Text

__id__ = "flow_frozen_glass"
__name__ = "FLOW Frozen Glass"
__description__ = "Frozen-glass appearance foundation for AyuGram Android."
__author__ = "andreshayak-bit"
__version__ = "0.1.0"
__icon__ = "exteraPlugins/1"
__category__ = ["appearance"]


class FlowFrozenGlassPlugin(BasePlugin):
    """Safe bootstrap plugin. Native UI styling is intentionally not hooked yet."""

    def on_plugin_load(self):
        self.logger.info("FLOW Frozen Glass %s loaded", __version__)

    def on_plugin_unload(self):
        self.logger.info("FLOW Frozen Glass unloaded")

    def _on_preview_toggle(self, enabled: bool):
        self.set_setting("preview_enabled", enabled)
        self.logger.info(
            "Preview preference changed to %s; native styling is not active in this bootstrap build",
            enabled,
        )

    def create_settings(self) -> List[Any]:
        preview_enabled = self.get_setting("preview_enabled", False)
        return [
            Header(text="FLOW Frozen Glass"),
            Text(
                text="Bootstrap 0.1.0",
                subtext="Плагин проверяет загрузку и экран настроек. Нативное оформление чатов пока не включено.",
            ),
            Header(text="Подготовка оформления"),
            Switch(
                key="preview_enabled",
                text="Подготовить визуальный слой",
                subtext="Сохраняет настройку для следующего этапа. Пока не меняет интерфейс AyuGram.",
                default=preview_enabled,
                on_change=self._on_preview_toggle,
            ),
            Text(
                text="Стиль",
                subtext="Тёмный графит • ледяное стекло • холодные голубые акценты",
            ),
        ]
