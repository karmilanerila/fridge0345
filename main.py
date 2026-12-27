# Fridge complaint entry: writes exactly one line to /output/entry.txt.
import os

ENTRY = "You opened me 14 times tonight hoping new food would spawn, then blamed the same leftover rice — I am a fridge, not a slot machine."


def main():
    # Ensure the output directory exists before writing the entry.
    os.makedirs("/output", exist_ok=True)
    # ENTRY is a single line of 131 characters, within the 1-280 limit.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
