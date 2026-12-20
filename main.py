import os


def entry_text():
    # One line, under the limit, from an alarm that has given up.
    parts = [
        "Snooze five. Fine.",
        "I told your boss, your mom, and your 9 a.m. dentist",
        "you died heroically in your sleep.",
    ]
    return " ".join(parts)


def main():
    text = entry_text()
    assert len(text) <= 120, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
