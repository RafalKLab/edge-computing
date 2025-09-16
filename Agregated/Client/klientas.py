# client.py
import time
from collections import deque
from datetime import datetime
import getpass
import requests
from pynput import keyboard
import os

SERVER_URL = "http://localhost:5000/upload"
AGG_INTERVAL = 10  #15 * 60 15 min in seconds

USER_ID = getpass.getuser()
keystrokes = deque()
last_send_time = time.time()

# Local folder to store all key presses
LOCAL_LOG_DIR = "./keystroke_logs"
os.makedirs(LOCAL_LOG_DIR, exist_ok=True)

def store_locally(key):
    """Append key press to a local text file with timestamp"""
    now = datetime.utcnow().isoformat()
    filename = os.path.join(LOCAL_LOG_DIR, f"{USER_ID}.txt")
    with open(filename, "a") as f:
        f.write(f"{now} - {key}\n")

def send_aggregated_data():
    global keystrokes, last_send_time
    now = datetime.utcnow()
    interval_start = datetime.utcfromtimestamp(last_send_time)
    interval_end = now
    count = len(keystrokes)

    payload = {
        "user_id": USER_ID,
        "interval_start": interval_start.isoformat(),
        "interval_end": interval_end.isoformat(),
        "key_count": count
    }
    print(payload)
    try:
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
    store_locally(key)  # save every key press locally
    if time.time() - last_send_time >= AGG_INTERVAL:
        send_aggregated_data()

if __name__ == "__main__":
    from threading import Thread

    def periodic_send():
        while True:
            time.sleep(AGG_INTERVAL)
            send_aggregated_data()

    Thread(target=periodic_send, daemon=True).start()
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
