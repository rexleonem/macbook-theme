#!/usr/bin/env python3
"""Keep MacBook theme variants in sync with GNOME's color-scheme setting.

GTK4/libadwaita and GNOME's wallpaper switch automatically via
prefers-color-scheme / picture-uri-dark. GTK3, Metacity, icons, Ubuntu Dock
and GNOME Shell need their theme name switched explicitly; this daemon does
that live whenever org.gnome.desktop.interface color-scheme changes.

Usage:
  macbook-theme-sync.py --now     # apply current scheme once and exit
  macbook-theme-sync.py           # apply now, then watch for changes
  macbook-theme-sync.py --schedule # additionally switch at 07:00 / 19:00
"""
import argparse
import datetime
import os
import sys
import gi

gi.require_version("Gio", "2.0")
gi.require_version("GLib", "2.0")
from gi.repository import Gio, GLib

IFACE = Gio.Settings.new("org.gnome.desktop.interface")
WM = Gio.Settings.new("org.gnome.desktop.wm.preferences")
DOCK = Gio.Settings.new("org.gnome.shell.extensions.dash-to-dock")
USER_THEME_SCHEMA = "org.gnome.shell.extensions.user-theme"
USER_THEME_SCHEMA_DIR = os.path.expanduser(
    "~/.local/share/gnome-shell/extensions/"
    "user-theme@gnome-shell-extensions.gcampax.github.com/schemas"
)

PALETTE = {
    "light": {
        "theme": "MacBook",
        "icon": "MacBook",
        "dock_color": "#f5f5f8",
        "dock_opacity": 0.72,
    },
    "dark": {
        "theme": "MacBook-Dark",
        "icon": "MacBook-Dark",
        "dock_color": "#2c2c2e",
        "dock_opacity": 0.75,
    },
}


def is_dark():
    return IFACE.get_string("color-scheme") == "prefer-dark"


def set_if_different(settings, key, value):
    current = settings.get_value(key)
    target = GLib.Variant(current.get_type_string(), value)
    if current != target:
        settings.set_value(key, target)


def get_shell_settings():
    """User Themes schema lives inside the extension dir, not the global path."""
    if not os.path.isdir(USER_THEME_SCHEMA_DIR):
        return None
    source = Gio.SettingsSchemaSource.new_from_directory(
        USER_THEME_SCHEMA_DIR, Gio.SettingsSchemaSource.get_default(), False
    )
    schema = source.lookup(USER_THEME_SCHEMA, True)
    return Gio.Settings.new_full(schema, None, None) if schema else None


SHELL_SETTINGS = get_shell_settings()


def apply():
    mode = "dark" if is_dark() else "light"
    p = PALETTE[mode]
    set_if_different(IFACE, "gtk-theme", p["theme"])
    set_if_different(IFACE, "icon-theme", p["icon"])
    set_if_different(WM, "theme", p["theme"])
    set_if_different(DOCK, "background-color", p["dock_color"])
    set_if_different(DOCK, "background-opacity", p["dock_opacity"])
    if SHELL_SETTINGS is not None:
        set_if_different(SHELL_SETTINGS, "name", p["theme"])
    print(f"[macbook-theme] applied {mode} variant ({p['theme']})", flush=True)
    return mode


def schedule_tick():
    hour = datetime.datetime.now().hour
    desired = "prefer-dark" if hour >= 19 or hour < 7 else "default"
    if IFACE.get_string("color-scheme") != desired:
        IFACE.set_string("color-scheme", desired)
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--now", action="store_true", help="apply once and exit")
    parser.add_argument("--schedule", action="store_true",
                        help="auto-switch light at 07:00 and dark at 19:00")
    args = parser.parse_args()

    IFACE.connect("changed::color-scheme", lambda *_: apply())
    apply()
    if args.now:
        return 0
    if args.schedule:
        schedule_tick()
        GLib.timeout_add_seconds(60, schedule_tick)
    GLib.MainLoop().run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
