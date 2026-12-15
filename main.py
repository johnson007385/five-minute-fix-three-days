"""Deterministic make.fun entry: writes one status line to /output/entry.txt."""
import os

ENTRY = '✅ Five-minute fix shipped in just three days! I changed one line, then every line that believed it.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
