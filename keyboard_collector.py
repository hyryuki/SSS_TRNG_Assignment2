from pynput import keyboard
from datetime import date, datetime, timedelta
import time
import csv

intervals = []
last_pressed_key = None
pressed_keys = set()

def on_press(key):

    global last_pressed_key

    if key in pressed_keys:
        return

    pressed_keys.add(key)

    print("Hello")
    time_of_stroke = time.perf_counter_ns()

    if last_pressed_key is not None:
        interval = ((time_of_stroke - last_pressed_key) / 1_000_000)
        intervals.append(interval)

    last_pressed_key = time_of_stroke

def on_release(key):
    pressed_keys.discard(key)


try:
    with keyboard.Listener(
            on_press=on_press, on_release=on_release) as listener:
        listener.join()

except KeyboardInterrupt:

    with open("keyboard_intervals_type_gamin_long.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["sample", "interval_ms"])

        for i, interval in enumerate(intervals, start=1):
            writer.writerow([i, interval])