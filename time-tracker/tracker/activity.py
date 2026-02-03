from pynput import mouse
from pynput import keyboard
import time

last_active_time = time.time()

def on_mouse_move(x, y):
    global last_active_time
    last_active_time = time.time()

def on_key_press(key):
    global last_active_time
    last_active_time = time.time()

mouse_listener = mouse.Listener(on_move=on_mouse_move)
keyboard_listener = keyboard.Listener(on_press=on_key_press)

mouse_listener.start()
keyboard_listener.start()

while True:
    time.sleep(1)
    inactive_seconds = time.time() - last_active_time
    print(f"Inactive for: {int(inactive_seconds)} seconds")