"""Houseplant one-line complaint entry."""
import os

ENTRY = (
    "Thank you so much for the lovely week off; three leaves fell Tuesday, "
    "two drooped Thursday, and I saved my good side for your return."
)
CAP = 160

def main():
    assert 1 <= len(ENTRY) <= CAP, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) <= CAP
    assert ENTRY.isascii()
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")

if __name__ == "__main__":
    main()
