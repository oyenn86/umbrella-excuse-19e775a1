import os

ENTRY = "I survived a hundred drizzles, but you opened me straight into a sideways gust while sprinting through a puddle to a meeting you were already late for, and my warranty never covered parachute duty."

assert "\n" not in ENTRY
assert len(ENTRY) <= 200
assert ENTRY.count(".") == 1 and ENTRY.endswith(".")

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass

print(ENTRY)
