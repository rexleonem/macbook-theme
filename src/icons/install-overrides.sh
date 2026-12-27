#!/usr/bin/env bash
# Override .desktop entries whose Icon= is an absolute path so our macOS-style
# squircle icons can be used in the dock and app grid.
set -euo pipefail

OVERRIDES="$HOME/.local/share/applications"
mkdir -p "$OVERRIDES"

override_icon() {
  local desktop="$1" new_icon="$2" src=""
  for base in /usr/share/applications /var/lib/snapd/desktop/applications "$HOME/.local/share/applications"; do
    if [[ -f "$base/$desktop" ]] && [[ "$base" != "$OVERRIDES" ]]; then
      src="$base/$desktop"
      break
    fi
  done
  [[ -n "$src" ]] || return 0
  if grep -q "^Icon=$new_icon$" "$OVERRIDES/$desktop" 2>/dev/null; then
    return 0
  fi
  sed -E "s|^Icon=.*|Icon=$new_icon|" "$src" > "$OVERRIDES/$desktop"
  mkdir -p "$HOME/.config/macbook-theme"
  printf '%s\n' "$desktop" >> "$HOME/.config/macbook-theme/icon-overrides.txt"
  printf '  %s -> %s\n' "$desktop" "$new_icon"
}
: > "$HOME/.config/macbook-theme/icon-overrides.txt"

override_icon "firefox_firefox.desktop" "firefox"
override_icon "snap-store_snap-store.desktop" "snap-store"
