import os

LINE = "Good news: the migration worked. Bad news: it worked on production, and our last backup is from 2021."

assert "\n" not in LINE and 1 <= len(LINE) <= 140, "entry must be one line of 1-140 characters"

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
