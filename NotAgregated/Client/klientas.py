# client.py
import time
from collections import deque
from datetime import datetime
import getpass
import requests
from pynput import keyboard
import os
import jwt

SERVER_URL = "http://localhost:5000/upload"
AGG_INTERVAL = 10  #15 * 60 15 min in seconds

USER_ID = getpass.getuser()
keystrokes = deque()
last_send_time = time.time()

# Local folder to store all key presses
LOCAL_LOG_DIR = "./keystroke_logs"
os.makedirs(LOCAL_LOG_DIR, exist_ok=True)

JWT_SECRET = "supersecret"
JWT_ALG = "HS256"

def send_not_aggregated_data():
    global keystrokes, last_send_time
    now = datetime.utcnow()
    interval_start = datetime.utcfromtimestamp(last_send_time)
    interval_end = now

    payload = {"keystrokes": list(keystrokes)}
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALG)
    payload = {
        "user_id": USER_ID,
        "interval_start": interval_start.isoformat(),
        "interval_end": interval_end.isoformat(),
        "token": token
    }
    print(payload)
    try:
        count = len(keystrokes)
        t0 = time.perf_counter()
        r = requests.post(SERVER_URL, json=payload)
        t1 = time.perf_counter()  # end timer
        duration_ms = (t1 - t0) * 1000
        print(f"Sent {count} keystrokes. Status: {r.status_code}. Took {duration_ms:.1f} ms")
    except Exception as e:
        print("Error sending data:", e)

    keystrokes.clear()
    last_send_time = time.time()

def on_press(key):
    ts = time.time()
    keystrokes.append(ts)
    if time.time() - last_send_time >= AGG_INTERVAL:
        send_not_aggregated_data()

if __name__ == "__main__":
    from threading import Thread

    def periodic_send():
        while True:
            time.sleep(AGG_INTERVAL)
            send_not_aggregated_data()

    Thread(target=periodic_send, daemon=True).start()
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
