import tkinter as tk
import threading
import msvcrt
from datetime import datetime
import json
LOG_FILE = "keystrokes.json"
logging_active = False
def log_keys():
    global logging_active
    while logging_active:
        if msvcrt.kbhit():
            key = msvcrt.getwch()
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            entry = {"datetime": timestamp, "key": repr(key)}
            with open(LOG_FILE, "a") as f:
                json.dump(entry, f)
                f.write("\n")
def start_logging():
    global logging_active
    if not logging_active:
        logging_active = True
        status.config(text="Logging: ON")
        threading.Thread(target=log_keys, daemon=True).start()
def stop_logging():
    global logging_active
    logging_active = False
    status.config(text="Logging: OFF")
root = tk.Tk()
root.title("Logger Control")
root.geometry("250x150")
start_btn = tk.Button(root, text="Start Logging", command=start_logging)
start_btn.pack(pady=10)
stop_btn = tk.Button(root, text="Stop Logging", command=stop_logging)
stop_btn.pack(pady=5)
status = tk.Label(root, text="Logging: OFF")
status.pack(pady=10)
root.mainloop()