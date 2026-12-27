# MacBook Theme for Ubuntu (GNOME)

A custom, original macOS-inspired desktop theme built from scratch for Ubuntu 26.04 / GNOME 50 on Wayland. No sudo, no third-party theme forks — just layered CSS, original generated SVG/icon artwork, wallpapers, a light/dark sync daemon, and a small animation extension.

> **About Apple assets:** Apple's SF Pro / SF Mono fonts and macOS icon artwork are proprietary and are not redistributed here. This theme uses the closest freely licensed equivalents (Geist / Geist Mono) and original SVG recreations of the macOS design language.

## What's included

| Feature | Implementation |
|---|---|
| Traffic-light window buttons | GTK3 CSS, GTK4/libadwaita CSS, and Metacity-1 PNG decorations (red `#ff5f57`, yellow `#febc2e`, green `#28c840`) on the left |
| Automatic light / dark | Wallpaper via GNOME `picture-uri` / `picture-uri-dark`; GTK4 via `@media (prefers-color-scheme: dark)`; GTK3, Metacity, icons, shell and dock via the sync daemon |
| Wallpapers | Two 3072×1728 flowing-gradient wallpapers, generated with `src/backgrounds/generate-wallpapers.py` |
| Dock | Ubuntu Dock at bottom, centered, floating frosted panel with 44px icons and running dots |
| Top bar & overview | GNOME Shell CSS (User Themes extension) — frosted translucent bar, Geist typography, rounded menus |
| Icons | 49 original macOS-style SVGs: blue folders, trash/drive, squircle app icons (Finder/Files, Terminal, Settings, Chrome, Firefox, Opencode, Claude, Calendar, Photos, Music, App Center, …) and SF Symbols-like menu bar status icons; inherits Yaru for the rest |
| Fonts | **Geist** (UI/display) and **Geist Mono** (terminal), SIL OFL 1.1 — close open-source matches for SF Pro / SF Mono, with Inter as fallback |
| macOS animations | Custom `MacBook Animations` GNOME Shell extension: proximity-based **Dock magnification** (Gaussian falloff + eased scale/lift), **Genie-style minimize** into the dock icon, **spring window open/close**, plus CSS easing on menus, dock and overview |

## Install & activate

```bash
git clone https://github.com/rexleonem/macbook-theme.git
cd macbook-theme
./install.sh     # generates assets, installs fonts/themes/icons/extensions to ~ (no sudo)
./apply.sh       # applies gsettings + starts the light/dark sync daemon
```

### One-time shell reload

GNOME Shell loads user extensions only at startup. Log out and back in once after installing so the *User Themes* and *MacBook Animations* extensions load. Shell CSS is already active if you previously logged out; the animations extension activates on the next login.

## Customizing animations

Open the extension preferences:

```bash
gnome-extensions prefs macbook-animations@macbook-theme.local
```

Toggles: Dock magnification, peak magnification (1.0–1.7×), Genie-style minimize, and spring window animations.

## Switching light / dark

- Follows `org.gnome.desktop.interface color-scheme`:
  - `gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'` → dark
  - `gsettings set org.gnome.desktop.interface color-scheme 'default'` → light
- Or enable automatic day/night switching (07:00 light, 19:00 dark):
  ```bash
  python3 ~/.local/bin/macbook-theme-sync.py --schedule &
  ```
  (replace the `Exec` line in `~/.config/autostart/macbook-theme-sync.desktop` to persist across logins).

## Project layout

```
assets/                 # User Themes extension zip, Geist OFL license
src/
  background/           # Wallpaper generator
  icons/                # SVG icon generators + .desktop icon overrides
  theme/                # GTK3 tokens/rules, GTK4 override, GNOME Shell CSS, Metacity XML + assets
  sync/                 # Light/dark watcher + autostart entry
  extension/            # MacBook Animations GNOME Shell extension + prefs + schema
wallpapers/             # Generated light/dark PNGs
install.sh / apply.sh / revert.sh
```

Edit files under `src/` and rerun `./install.sh` so changes survive reinstalls.

## Revert

```bash
./revert.sh           # restores all saved gsettings + GTK4 CSS, stops sync daemon
./revert.sh --remove  # also removes installed theme, icon, wallpaper, desktop overrides and extensions
```

Original settings are saved on first install at `~/.config/macbook-theme/settings-backup.txt`.

## License

Theme code, CSS, scripts and original SVG artwork: MIT.
Geist / Geist Mono fonts: SIL Open Font License 1.1 (see `assets/Geist-OFL.txt`).
Inter font: SIL Open Font License 1.1.
Bundled *User Themes* extension: GPL-2.0-or-later (upstream GNOME Shell Extensions).
