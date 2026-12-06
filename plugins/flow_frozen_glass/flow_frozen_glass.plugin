from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Header, Switch, Text

__id__ = "flow_frozen_glass"
__name__ = "FLOW Frozen Glass"
__description__ = "Frozen-glass appearance foundation for AyuGram Android."
__author__ = "andreshayak-bit"
__version__ = "0.2.0"
__icon__ = "exteraPlugins/1"
__sdk_version__ = ">=1.4.6.4"
__category__ = ["appearance"]


class FlowFrozenGlassPlugin(BasePlugin):
    """Compatibility diagnostic build; no native chat hooks are installed."""

    def on_plugin_load(self):
        partial_hooks = (
            "hook_call_site",
            "hook_field_read",
            "hook_field_write",
            "hook_string_constant",
            "hook_return_value",
        )
        available = [name for name in partial_hooks if callable(getattr(self, name, None))]
        self._partial_api_available = len(available) == len(partial_hooks)
        self.logger.info(
            "FLOW Frozen Glass %s loaded; Partial Hooks SDK API: %s (%s/5)",
            __version__,
            self._partial_api_available,
            len(available),
        )

    def on_plugin_unload(self):
        self.logger.info("FLOW Frozen Glass unloaded")

    def _on_preview_toggle(self, enabled: bool):
        self.set_setting("preview_enabled", enabled)
        self.logger.info(
            "Preview preference changed to %s; native styling is not active in this diagnostic build",
            enabled,
        )

    def create_settings(self) -> List[Any]:
        preview_enabled = self.get_setting("preview_enabled", False)
        partial_api = getattr(self, "_partial_api_available", None)
        if partial_api is True:
            diagnostic = "SDK API Partial Hooks: обнаружен. Наличие exteraHook 1.0 ещё требует runtime-проверки."
        elif partial_api is False:
            diagnostic = "SDK API Partial Hooks: недоступен в этом экземпляре плагина."
        else:
            diagnostic = "SDK API Partial Hooks: проверка не выполнена."
        return [
            Header(text="FLOW Frozen Glass"),
            Text(
                text="Диагностика 0.2.0",
                subtext="Проверяем API для безопасного изменения отдельных элементов интерфейса.",
            ),
            Header(text="Совместимость"),
            Text(
                text="Python SDK 1.4.6.4",
                subtext=diagnostic,
            ),
            Header(text="Подготовка оформления"),
            Switch(
                key="preview_enabled",
                text="Подготовить визуальный слой",
                subtext="Пока не меняет нативный интерфейс чатов.",
                default=preview_enabled,
                on_change=self._on_preview_toggle,
            ),
            Text(
                text="Стиль",
                subtext="Тёмный графит • ледяное стекло • холодные голубые акценты",
            ),
        ]
