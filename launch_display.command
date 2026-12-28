#!/bin/zsh
cd "$(dirname "$0")"
DISPLAY_URL="http://127.0.0.1:6805/display"
SCREEN2_X="${SCREEN2_X:-1920}"
SCREEN2_Y="${SCREEN2_Y:-0}"
if [ -d "/Applications/Google Chrome.app" ]; then
  open -na "Google Chrome" --args --app="$DISPLAY_URL" --kiosk --window-position="$SCREEN2_X,$SCREEN2_Y"
elif [ -d "/Applications/Chromium.app" ]; then
  open -na "Chromium" --args --app="$DISPLAY_URL" --kiosk --window-position="$SCREEN2_X,$SCREEN2_Y"
else
  open "$DISPLAY_URL"
fi
