#!/usr/bin/env bash
# Undo MacBook theme settings. Pass --remove to also delete installed theme files.
set -euo pipefail

SNAPSHOT="$HOME/.config/macbook-theme/settings-backup.txt"
SYNC="$HOME/.local/bin/macbook-theme-sync.py"

log() { printf '\033[1;34m==>\033[0m %s\n' "$*"; }

log "Stopping sync daemon"
pkill -f '[m]acbook-theme-sync.py' 2>/dev/null || true
rm -f "$HOME/.config/autostart/macbook-theme-sync.desktop"

if [[ -f "$SNAPSHOT" ]]; then
  log "Restoring previous gsettings"
  while read -r schema key value; do
    [[ -z "${schema:-}" ]] && continue
    gsettings set "$schema" "$key" "$value" || true
  done < "$SNAPSHOT"
else
  printf '\033[1;33mWARN:\033[0m No settings snapshot found at %s\n' "$SNAPSHOT"
fi

if [[ -f "$HOME/.config/gtk-4.0/gtk.css.macbook-backup" ]]; then
  mv "$HOME/.config/gtk-4.0/gtk.css.macbook-backup" "$HOME/.config/gtk-4.0/gtk.css"
elif grep -q "MacBook theme" "$HOME/.config/gtk-4.0/gtk.css" 2>/dev/null; then
  rm -f "$HOME/.config/gtk-4.0/gtk.css"
fi

if [[ "${1:-}" == "--remove" ]]; then
  log "Removing installed theme files"
  rm -rf "$HOME/.themes/MacBook" "$HOME/.themes/MacBook-Dark" \
         "$HOME/.local/share/icons/MacBook" "$HOME/.local/share/icons/MacBook-Dark" \
         "$HOME/.local/share/backgrounds/MacBook" "$SYNC"
  gnome-extensions disable user-theme@gnome-shell-extensions.gcampax.github.com 2>/dev/null || true
  gnome-extensions disable macbook-animations@macbook-theme.local 2>/dev/null || true
  rm -rf "$HOME/.local/share/gnome-shell/extensions/user-theme@gnome-shell-extensions.gcampax.github.com" \
         "$HOME/.local/share/gnome-shell/extensions/macbook-animations@macbook-theme.local"
  if [[ -f "$HOME/.config/macbook-theme/icon-overrides.txt" ]]; then
    while read -r desktop; do
      [[ -n "$desktop" ]] && rm -f "$HOME/.local/share/applications/$desktop"
    done < "$HOME/.config/macbook-theme/icon-overrides.txt"
  fi
fi

log "Reverted."
