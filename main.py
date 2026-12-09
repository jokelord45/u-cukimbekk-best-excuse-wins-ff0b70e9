"""Deadline excuse: the reminder fired in the anti-reminder meeting (1-140 chars)."""
import os

ENTRY = "I missed the deadline because my calendar reminder fired during the meeting where we agreed to stop trusting calendar reminders."
LIMIT = 140
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)


def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
