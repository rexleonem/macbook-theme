#!/usr/bin/env bash
# Apply the MacBook theme to the running desktop. No sudo required.
set -euo pipefail

HOME_DIR="${HOME}"
BG="$HOME_DIR/.local/share/backgrounds/MacBook"
SYNC="$HOME_DIR/.local/bin/macbook-theme-sync.py"

log() { printf '\033[1;34m==>\033[0m %s\n' "$*"; }

# Typography — Geist / Geist Mono are open-source SF Pro / SF Mono equivalents
log "Setting typography and accent"
gsettings set org.gnome.desktop.interface font-name 'Geist 11'
gsettings set org.gnome.desktop.interface document-font-name 'Geist 11'
gsettings set org.gnome.desktop.interface monospace-font-name 'Geist Mono 11'
gsettings set org.gnome.desktop.wm.preferences titlebar-font 'Geist SemiBold 11'
gsettings set org.gnome.desktop.wm.preferences titlebar-uses-system-font false
gsettings set org.gnome.desktop.interface accent-color 'blue'

# macOS window button order: red / yellow / green on the left
gsettings set org.gnome.desktop.wm.preferences button-layout 'close,minimize,maximize:'

# Wallpapers (GNOME picks light/dark automatically via color-scheme)
log "Setting wallpapers"
gsettings set org.gnome.desktop.background picture-uri "file://$BG/macbook-light.png"
gsettings set org.gnome.desktop.background picture-uri-dark "file://$BG/macbook-dark.png"
gsettings set org.gnome.desktop.background picture-options 'zoom'

# Menu bar clock closer to macOS
gsettings set org.gnome.desktop.interface clock-format '12h'
gsettings set org.gnome.desktop.interface clock-show-date true
gsettings set org.gnome.desktop.interface clock-show-weekday true

# macOS-style bottom, centered, floating frosted dock
log "Configuring dock"
D="org.gnome.shell.extensions.dash-to-dock"
gsettings set "$D" dock-position 'BOTTOM'
gsettings set "$D" extend-height false
gsettings set "$D" dock-fixed true
gsettings set "$D" autohide false
gsettings set "$D" intellihide false
gsettings set "$D" custom-background-color true
gsettings set "$D" transparency-mode 'FIXED'
gsettings set "$D" max-alpha 0.85
gsettings set "$D" min-alpha 0.72
gsettings set "$D" apply-custom-theme true
gsettings set "$D" custom-theme-shrink true
gsettings set "$D" force-straight-corner false
gsettings set "$D" dash-max-icon-size 44
gsettings set "$D" show-trash false
gsettings set "$D" show-mounts false
gsettings set "$D" running-indicator-style 'DOTS'

# Enable shell extensions if GNOME Shell has already loaded them
if gnome-extensions list 2>/dev/null | grep -q '^user-theme@'; then
  gnome-extensions enable user-theme@gnome-shell-extensions.gcampax.github.com || true
else
  printf '\033[1;33mWARN:\033[0m User Themes extension not active yet; log out/in once to enable shell theming.\n'
fi
if gnome-extensions list 2>/dev/null | grep -q '^macbook-animations@'; then
  gnome-extensions enable macbook-animations@macbook-theme.local || true
else
  printf '\033[1;33mWARN:\033[0m MacBook Animations extension not loaded yet; log out/in once to activate.\n'
fi

# Apply current light/dark variant and start the watcher
log "Syncing light/dark variant"
if ! pgrep -f '[m]acbook-theme-sync.py' >/dev/null; then
  nohup python3 "$SYNC" >/dev/null 2>&1 &
fi
python3 "$SYNC" --now

log "MacBook theme applied."
