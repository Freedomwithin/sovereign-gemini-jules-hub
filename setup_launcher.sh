#!/bin/bash

# Get the absolute path to the directory where this script is located
APP_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
DESKTOP_FILE="$HOME/Desktop/Sovereign_AI_Hub.desktop"

echo "Configuring Sovereign AI Hub launcher in: $APP_DIR"

# 1. Create the launch.sh script dynamically
cat <<EOF > "$APP_DIR/launch.sh"
#!/bin/bash
cd "$APP_DIR"
source venv/bin/activate
"$APP_DIR/venv/bin/python3" "$APP_DIR/main.py"
EOF

# 2. Make launch.sh executable
chmod +x "$APP_DIR/launch.sh"

# 3. Create the .desktop file on the user's Desktop
cat <<EOF > "$DESKTOP_FILE"
[Desktop Entry]
Version=1.0
Type=Application
Name=Sovereign AI Hub
Comment=AI Dashboard for Gemini & Jules CLI
Exec=$APP_DIR/launch.sh
Icon=$APP_DIR/assets/sovereign_hub.png
Path=$APP_DIR
Terminal=false
StartupNotify=true
Categories=Development;Utility;
EOF

# 4. Make the desktop file executable
chmod +x "$DESKTOP_FILE"

echo "Installation complete! Look for 'Sovereign AI Hub' on your desktop."
echo "Note: On Linux Mint, right-click the icon and select 'Allow Launching' if prompted."
