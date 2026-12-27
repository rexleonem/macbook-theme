#!/usr/bin/env bash
# Install the MacBook theme for Ubuntu (GNOME) into ~/.themes, ~/.local/share, ~/.config.
# No sudo required. Run ./apply.sh to activate, or ./revert.sh to undo settings.
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
THEMES="$HOME/.themes"
ICONS="$HOME/.local/share/icons"
BG="$HOME/.local/share/backgrounds/MacBook"
CFG="$HOME/.config"
BIN="$HOME/.local/bin"
EXT_UUID="user-theme@gnome-shell-extensions.gcampax.github.com"
SNAPSHOT="$CFG/macbook-theme/settings-backup.txt"

log() { printf '\033[1;34m==>\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33mWARN:\033[0m %s\n' "$*"; }

# 1. Generate source assets (wallpapers, icons, metacity traffic lights)
log "Generating wallpapers, icons and window-button assets"
python3 "$SRC/src/backgrounds/generate-wallpapers.py"
python3 "$SRC/src/icons/generate-icons.py"
python3 "$SRC/src/icons/generate-extra-icons.py"
python3 "$SRC/src/theme/metacity-1/generate-assets.py" >/dev/null

# 2. Install Geist + Inter fonts (open-source SF Pro / SF Mono equivalents)
if [[ ! -f "$HOME/.local/share/fonts/Inter/Inter-Regular.ttf" ]]; then
  log "Installing Inter font"
  TMP="$(mktemp -d)"
  curl -fsSL --max-time 120 -o "$TMP/inter.zip" \
    "https://github.com/rsms/inter/releases/download/v4.1/Inter-4.1.zip"
  unzip -oq "$TMP/inter.zip" -d "$TMP/inter"
  mkdir -p "$HOME/.local/share/fonts/Inter"
  cp "$TMP/inter/extras/ttf/Inter-"{Regular,Medium,SemiBold,Bold}.ttf \
     "$HOME/.local/share/fonts/Inter/"
  rm -rf "$TMP"
  fc-cache -f "$HOME/.local/share/fonts/Inter"
fi

if [[ ! -f "$HOME/.local/share/fonts/Geist/Geist-Regular.ttf" ]]; then
  log "Installing Geist and Geist Mono fonts (SF Pro / SF Mono equivalents)"
  TMP="$(mktemp -d)"
  curl -fsSL --max-time 120 -o "$TMP/geist.zip" \
    "https://github.com/vercel/geist-font/releases/download/v1.10.0/geist-font-v1.10.0.zip"
  unzip -oq "$TMP/geist.zip" -d "$TMP/geist"
  mkdir -p "$HOME/.local/share/fonts/Geist"
  cp "$TMP/geist/geist-font/Geist/ttf/Geist-"{Regular,Medium,SemiBold,Bold,Italic}.ttf \
     "$HOME/.local/share/fonts/Geist/"
  cp "$TMP/geist/geist-font/GeistMono/ttf/GeistMono-"{Regular,Medium,SemiBold}.ttf \
     "$HOME/.local/share/fonts/Geist/"
  rm -rf "$TMP"
  fc-cache -f "$HOME/.local/share/fonts/Geist"
fi

# 3. Save a one-time snapshot of settings we change (for revert.sh)
if [[ ! -f "$SNAPSHOT" ]]; then
  mkdir -p "$(dirname "$SNAPSHOT")"
  {
    for entry in \
      "org.gnome.desktop.interface gtk-theme" \
      "org.gnome.desktop.interface icon-theme" \
      "org.gnome.desktop.interface font-name" \
      "org.gnome.desktop.interface document-font-name" \
      "org.gnome.desktop.interface monospace-font-name" \
      "org.gnome.desktop.interface accent-color" \
      "org.gnome.desktop.interface clock-format" \
      "org.gnome.desktop.interface clock-show-date" \
      "org.gnome.desktop.interface clock-show-weekday" \
      "org.gnome.desktop.wm.preferences theme" \
      "org.gnome.desktop.wm.preferences button-layout" \
      "org.gnome.desktop.wm.preferences titlebar-font" \
      "org.gnome.desktop.background picture-uri" \
      "org.gnome.desktop.background picture-uri-dark" \
      "org.gnome.desktop.background picture-options" \
      "org.gnome.shell.extensions.dash-to-dock dock-position" \
      "org.gnome.shell.extensions.dash-to-dock extend-height" \
      "org.gnome.shell.extensions.dash-to-dock dock-fixed" \
      "org.gnome.shell.extensions.dash-to-dock autohide" \
      "org.gnome.shell.extensions.dash-to-dock intellihide" \
      "org.gnome.shell.extensions.dash-to-dock background-color" \
      "org.gnome.shell.extensions.dash-to-dock background-opacity" \
      "org.gnome.shell.extensions.dash-to-dock custom-background-color" \
      "org.gnome.shell.extensions.dash-to-dock transparency-mode" \
      "org.gnome.shell.extensions.dash-to-dock max-alpha" \
      "org.gnome.shell.extensions.dash-to-dock min-alpha" \
      "org.gnome.shell.extensions.dash-to-dock apply-custom-theme" \
      "org.gnome.shell.extensions.dash-to-dock custom-theme-shrink" \
      "org.gnome.shell.extensions.dash-to-dock force-straight-corner" \
      "org.gnome.shell.extensions.dash-to-dock dash-max-icon-size" \
      "org.gnome.shell.extensions.dash-to-dock show-trash" \
      "org.gnome.shell.extensions.dash-to-dock show-mounts" \
      "org.gnome.shell.extensions.dash-to-dock running-indicator-style"; do
      read -r schema key <<< "$entry"
      printf '%s %s %s\n' "$schema" "$key" "$(gsettings get "$schema" "$key")"
    done
  } > "$SNAPSHOT"
  log "Saved previous settings to $SNAPSHOT"
fi

# 4. Install wallpapers
log "Installing wallpapers"
mkdir -p "$BG"
cp "$SRC/wallpapers/macbook-light.png" "$BG/"
cp "$SRC/wallpapers/macbook-dark.png" "$BG/"

# 5. Build the two GTK3 / Metacity / GNOME Shell theme variants
log "Building ~/.themes/MacBook and ~/.themes/MacBook-Dark"
build_variant() {
  local name="$1" mode="$2"
  local dest="$THEMES/$name"
  rm -rf "$dest"
  mkdir -p "$dest/gtk-3.0" "$dest/gtk-4.0" "$dest/gnome-shell" "$dest/metacity-1"

  cat > "$dest/index.theme" <<EOF
[Desktop Entry]
Type=Theme
Name=$name
Comment=macOS-inspired theme for Ubuntu ($mode)
EOF

  cp "$SRC/src/theme/gtk-3.0/"* "$dest/gtk-3.0/"
  cp "$SRC/src/theme/gtk-4.0/gtk.css" "$dest/gtk-4.0/gtk.css"
  cp "$SRC/src/theme/gnome-shell/"* "$dest/gnome-shell/"

  if [[ "$mode" == "dark" ]]; then
    mv "$dest/gnome-shell/gnome-shell.css" "$dest/gnome-shell/_unused-light.css"
    mv "$dest/gnome-shell/gnome-shell-dark.css" "$dest/gnome-shell/gnome-shell.css"
    rm -f "$dest/gnome-shell/_unused-light.css"
    sed -e 's|@@TITLEBAR@@|#2c2c2e|' \
        -e 's|@@TITLEBAR_UNFOCUSED@@|#242426|' \
        -e 's|@@BORDER@@|#48484c|' \
        -e 's|@@BORDER_UNFOCUSED@@|#38383c|' \
        -e 's|@@TITLE_FG@@|#f5f5f7|' \
        -e 's|@@TITLE_FG_UNFOCUSED@@|#98989d|' \
        "$SRC/src/theme/metacity-1/metacity-theme-3.template.xml" \
        > "$dest/metacity-1/metacity-theme-3.xml"
  else
    rm -f "$dest/gnome-shell/gnome-shell-dark.css"
    sed -e 's|@@TITLEBAR@@|#f6f6f7|' \
        -e 's|@@TITLEBAR_UNFOCUSED@@|#eeeeef|' \
        -e 's|@@BORDER@@|#c8c8ce|' \
        -e 's|@@BORDER_UNFOCUSED@@|#d8d8dc|' \
        -e 's|@@TITLE_FG@@|#1d1d1f|' \
        -e 's|@@TITLE_FG_UNFOCUSED@@|#6e6e73|' \
        "$SRC/src/theme/metacity-1/metacity-theme-3.template.xml" \
        > "$dest/metacity-1/metacity-theme-3.xml"
  fi
  cp -r "$SRC/src/theme/metacity-1/assets" "$dest/metacity-1/"
  python3 -c "import xml.etree.ElementTree as ET; ET.parse('$dest/metacity-1/metacity-theme-3.xml')"
}
build_variant "MacBook" "light"
build_variant "MacBook-Dark" "dark"

# 6. Install icon themes
log "Installing icon themes"
for variant in light dark; do
  if [[ "$variant" == "light" ]]; then
    dest="$ICONS/MacBook"; index="$SRC/src/icons/index.theme"
  else
    dest="$ICONS/MacBook-Dark"; index="$SRC/src/icons/index-dark.theme"
  fi
  rm -rf "$dest"
  mkdir -p "$dest"
  cp "$index" "$dest/index.theme"
  cp -r "$SRC/src/icons/scalable" "$dest/"
done
bash "$SRC/src/icons/install-overrides.sh"

# 7. Install GTK4/libadwaita override
log "Installing GTK4 stylesheet"
mkdir -p "$CFG/gtk-4.0"
if [[ -f "$CFG/gtk-4.0/gtk.css" ]] && \
   ! grep -q "MacBook theme" "$CFG/gtk-4.0/gtk.css"; then
  cp "$CFG/gtk-4.0/gtk.css" "$CFG/gtk-4.0/gtk.css.macbook-backup"
fi
cp "$SRC/src/theme/gtk-4.0/gtk.css" "$CFG/gtk-4.0/gtk.css"

# 8. Install sync daemon + autostart
log "Installing light/dark sync daemon"
mkdir -p "$BIN" "$CFG/autostart"
cp "$SRC/src/sync/macbook-theme-sync.py" "$BIN/"
chmod +x "$BIN/macbook-theme-sync.py"
cp "$SRC/src/sync/macbook-theme-sync.desktop" "$CFG/autostart/macbook-theme-sync.desktop"

# 9. Install User Themes GNOME Shell extension (needed for shell theme)
EXT_DIR="$HOME/.local/share/gnome-shell/extensions/$EXT_UUID"
if [[ ! -d "$EXT_DIR" ]]; then
  log "Installing User Themes extension"
  TMP="$(mktemp -d)"
  if [[ -f "$SRC/assets/user-theme.zip" ]]; then
    cp "$SRC/assets/user-theme.zip" "$TMP/user-theme.zip"
  else
    curl -fsSL --max-time 60 -o "$TMP/user-theme.zip" \
      "https://extensions.gnome.org/download-extension/${EXT_UUID}.shell-extension.zip?version_tag=75092"
  fi
  mkdir -p "$EXT_DIR"
  unzip -oq "$TMP/user-theme.zip" -d "$EXT_DIR"
  rm -rf "$TMP"
  warn "GNOME Shell must be reloaded (log out and back in once) before the shell theme activates."
fi
# Apply MacBook dock/window animation hotfix to User Themes extension
if [[ -f "$SRC/src/extension/macbook-animations-inject.js" ]]; then
  cp "$SRC/src/extension/macbook-animations-inject.js" "$EXT_DIR/macbook-animations.js"
  cp "$SRC/src/extension/user-theme-extension.patched.js" "$EXT_DIR/extension.js"
fi

# 10. Install MacBook Animations GNOME Shell extension
ANIM_UUID="macbook-animations@macbook-theme.local"
ANIM_DIR="$HOME/.local/share/gnome-shell/extensions/$ANIM_UUID"
log "Installing MacBook Animations shell extension"
rm -rf "$ANIM_DIR"
mkdir -p "$ANIM_DIR"
cp "$SRC/src/extension/metadata.json" "$SRC/src/extension/extension.js" \
   "$SRC/src/extension/prefs.js" "$ANIM_DIR/"
cp -r "$SRC/src/extension/schemas" "$ANIM_DIR/"
glib-compile-schemas "$ANIM_DIR/schemas"

log "Installation complete. Run ./apply.sh to activate."
