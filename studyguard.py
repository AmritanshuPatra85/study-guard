import pyautogui
import pygetwindow as gw
import time
import sys

Blocked = ["whatsapp", "instagram", "facebook", "twitter"]
Allowed = ["visual studio", "youtube","code", "vscode", "pycharm", "notepad", "chrome - google docs"]

print("Study Guard on")
print("Press Ctrl+C to exit")

try:
    while True:
        active_window = gw.getActiveWindow()
        
        if active_window:
            title = active_window.title.lower()

         
            if any(word in title for word in Allowed):
                time.sleep(2)
                continue

         
            for word in Blocked:
                if word in title:
                    pyautogui.hotkey("alt", "f4")
                    time.sleep(0.5)
                    pyautogui.alert("Padh le bhai.", "STUDY MODE")
                    break

    
        x, y = pyautogui.position()
        pyautogui.moveTo(x + 1, y, duration=0.1)
        pyautogui.moveTo(x, y, duration=0.1)

        time.sleep(3)

except KeyboardInterrupt:
    print("Study Guard stopped.")
    sys.exit()

