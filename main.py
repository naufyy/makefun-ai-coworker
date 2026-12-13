import os

# One line, 92 chars: inside the gate (1-120 chars) and a single line.
ENTRY = "My AI coworker commented on my draft at 3 a.m.: \"Great start! I rewrote it while you slept.\""


def main():
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
