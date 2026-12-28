import os

os.makedirs("/output", exist_ok=True)  # sandbox root

with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write("Monday ate my alarm, my keys hid in yesterday's coat, and the bus left without me — I am filing a complaint with the calendar.")
