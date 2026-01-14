📚 Study Guard Bot

A Python-based distraction blocker built using PyAutoGUI that helps you stay focused while studying.
If you open distracting apps or websites like WhatsApp, Instagram, or YouTube, the bot automatically closes them and reminds you:

“Padh le bhai.”

🚀 Features

🛑 Automatically closes distracting windows

📢 Shows focus reminder popup

🖥️ Keeps laptop awake (prevents sleep)

🧠 Smart whitelist (won’t close study apps like VS Code, Notepad, Docs)

🆘 Emergency exit (Ctrl + C)

💡 Lightweight & simple

🔧 Fully customizable

🛠️ Requirements

Make sure you have Python installed.

Install required libraries:

pip install pyautogui pygetwindow

▶️ How to Run

Clone the repo or download the files

Open terminal in the project folder

Run:

python studyguard.py


To stop the bot:

Press Ctrl + C

⚙️ How It Works

Continuously checks which window is active

Reads its title

If the title contains blocked keywords like:

whatsapp

instagram

youtube

It automatically closes the window

Displays a reminder popup

Repeats forever

✏️ Customization
Block more apps

Edit this list in the code:

Blocked = ["whatsapp", "instagram", "youtube", "facebook", "twitter"]

Protect apps from being closed

Add apps you want to allow:

Allowed = ["visual studio", "vscode", "notepad", "docs"]

⚠️ Warning

This bot controls your mouse and keyboard.

Do NOT use it while:

Gaming

Presenting

In meetings

Doing critical tasks

Always keep Ctrl + C ready to exit.

