"""Standup status entry for a dentist-booking agent."""

import os


def entry_line():
    return (
        "Shipped: 38 tool calls to book one dentist visit. "
        "Working on: cancelling 37. "
        "Blocked: Dr. Rao's office confirmed all 38 and hired a second receptionist."
    )


def write_entry(line):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


def main():
    line = entry_line()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
