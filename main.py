LINE = "5:00 A.M. — rise and shine. Snooze me again and I'm telling your calendar you were awake for this."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
