import os
import subprocess
import threading
from flask import Flask

app = Flask(__name__)

bot_process = None

def start_bot():
    global bot_process

    if bot_process is None or bot_process.poll() is not None:
        bot_process = subprocess.Popen(
            ["python", "bot.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

@app.route("/")
def home():
    return "Bot Host Online"

def run_bot():
    start_bot()

if __name__ == "__main__":
    threading.Thread(target=run_bot).start()

    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
