"""CKAN 2.11 Bootstrap 5 theme plugin for SOCIEST Open Data Portal."""

from __future__ import annotations

from typing import Any

import ckan.plugins as plugins
import ckan.plugins.toolkit as tk


def sociest_plugin_enabled(plugin_name: str) -> bool:
    """Return True if the given CKAN plugin is currently loaded."""
    return plugins.plugin_loaded(plugin_name)


class SociestThemePlugin(plugins.SingletonPlugin):
    """Registers custom templates, static assets, and webassets for the SOCIEST theme."""

    plugins.implements(plugins.IConfigurer)
    plugins.implements(plugins.ITemplateHelpers)

    def update_config(self, config_: Any) -> None:
        tk.add_template_directory(config_, "templates")
        tk.add_public_directory(config_, "public")
        tk.add_resource("assets", "sociest_theme")

    def get_helpers(self) -> dict[str, Any]:
        return {
            "sociest_plugin_enabled": sociest_plugin_enabled,
        }
