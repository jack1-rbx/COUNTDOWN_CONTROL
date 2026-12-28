COUNTDOWN CONTROL - MAC SETUP

WHAT IT DOES
- Hosts a countdown control website on port 6805.
- Standard countdowns: 5, 10, 20, 30 and 60 seconds.
- New Year's countdown targets the next 1 January at local midnight.
- The countdown display is a separate page intended for Screen 2.
- When any countdown finishes, macOS plays audio/countdown.mp3 using afplay.

1. PUT THE FOLDER ON YOUR MAC
Unzip this folder somewhere convenient, such as your Desktop.

2. ADD YOUR MP3
Put the MP3 you want played at the end of every countdown into the audio folder.
Rename it exactly:
countdown.mp3

3. START THE SERVER
Double-click launch_server.command.
If macOS blocks it, open Terminal, run:
chmod +x launch_server.command launch_display.command
Then run:
./launch_server.command

The first run installs Flask. Keep the Terminal window open while using the system.

4. OPEN THE CONTROL PANEL
On the Mac or another device on the same Wi-Fi/network, visit:
http://192.168.0.51:6805

The Mac must actually have the address 192.168.0.51 for that exact URL to work. If its address changes, update the URL to the Mac's current LAN IP.

5. OPEN THE COUNTDOWN ON SCREEN 2
Connect the second display and make sure it is arranged to the right of the main display in macOS System Settings > Displays.
Double-click launch_display.command.

The launcher assumes Screen 2 begins 1920 pixels to the right of the primary display. If your primary display is a different width, open launch_display.command in a text editor and change:
SCREEN2_X="${SCREEN2_X:-1920}"
For example, use 1440 for a 1440-pixel-wide primary display.
You can also launch with a custom position from Terminal:
SCREEN2_X=1440 ./launch_display.command

Google Chrome is recommended for the clean kiosk display. The kiosk window hides browser tabs and controls. macOS display arrangement and menu-bar behaviour can vary by macOS version.

CONTROLS
- Click any duration or New Year's Countdown on the control website.
- STOP / CLEAR stops the active countdown and returns Screen 2 to READY.
- Audio is played by the Mac itself, not by the device viewing the control website.

NETWORK ACCESS
The Flask server listens on all network interfaces at port 6805. If another device cannot connect, check macOS Firewall settings and ensure Python is allowed to accept incoming connections.

TROUBLESHOOTING
- If port 6805 is already in use, close the other service using it or change PORT in app.py.
- If audio does not play, check that audio/countdown.mp3 exists and that the Mac's output volume is up.
- If Screen 2 does not open in the right place, adjust SCREEN2_X in launch_display.command.
- The display page polls the server, so keep the server running.

This is a starter local-network system. Do not expose port 6805 directly to the public internet.

CELEBRATION SCREEN
When any countdown finishes, Screen 2 switches to a full-screen Happy New Year celebration. The background flashes through different colours and the MP3 plays on the Mac. Press STOP / CLEAR on the control panel to return the display to READY.
