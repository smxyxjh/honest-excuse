import os

# Joke: no fake emergency — just daily dread and delegating to
# "Future Me", who turned out to be exactly the same person.
EXCUSE = (
    "Sorry I missed the deadline — I opened the file every day, felt a "
    "wave of dread, and decided Future Me would be braver, which was "
    "unfair to Future Me because he is also me."
)

assert 1 <= len(EXCUSE) <= 280, f"Excuse must be 1-280 chars, got {len(EXCUSE)}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE)
