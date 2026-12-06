from typing import Any, List

from base_plugin import BasePlugin
from hook_utils import get_method
from ui.settings import Header, Switch, Text

__id__ = "flow_frozen_glass"
__name__ = "FLOW Frozen Glass"
__description__ = "Frozen-glass appearance foundation for AyuGram Android."
__author__ = "andreshayak-bit"
__version__ = "0.3.0"
__icon__ = "exteraPlugins/1"
__sdk_version__ = ">=1.4.6.4"
__category__ = ["appearance"]


class FlowFrozenGlassPlugin(BasePlugin):
    """Runtime diagnostic for the standard Xposed hook API. No visual changes."""

    def on_plugin_load(self):
        self._hook_status = "not tested"
        try:
            target = get_method(
                "org.telegram.ui.Cells.ChatMessageCell",
                "measureTime",
                "org.telegram.messenger.MessageObject",
            )
            if target is None:
                self._hook_status = "target method not found"
            else:
                handle = self.hook_method(
                    target,
                    after=lambda param: self.logger.info(
                        "FLOW diagnostic: ChatMessageCell.measureTime hook reached"
                    ),
                )
                self._hook_status = "installed" if handle is not None else "installation failed"
        except Exception as exc:
            self._hook_status = "error: " + str(exc)
            self.logger.exception("FLOW Xposed hook diagnostic failed")

        self.logger.info("FLOW Frozen Glass %s: standard hook %s", __version__, self._hook_status)

    def on_plugin_unload(self):
        self.logger.info("FLOW Frozen Glass unloaded")

    def _on_preview_toggle(self, enabled: bool):
        self.set_setting("preview_enabled", enabled)

    def create_settings(self) -> List[Any]:
        preview_enabled = self.get_setting("preview_enabled", False)
        hook_status = getattr(self, "_hook_status", "not tested")
        return [
            Header(text="FLOW Frozen Glass"),
            Text(
                text="Диагностика 0.3.0",
                subtext="Проверка стандартного Xposed hook на методе ячейки сообщения. Внешний вид пока не меняется.",
            ),
            Header(text="Совместимость"),
            Text(
                text="Python SDK 1.4.6.4",
                subtext="Стандартный hook: " + hook_status,
            ),
            Header(text="Подготовка оформления"),
            Switch(
                key="preview_enabled",
                text="Подготовить визуальный слой",
                subtext="Сохраняет настройку. Нативное оформление чатов пока не включено.",
                default=preview_enabled,
                on_change=self._on_preview_toggle,
            ),
            Text(
                text="Стиль",
                subtext="Тёмный графит • ледяное стекло • холодные голубые акценты",
            ),
        ]
