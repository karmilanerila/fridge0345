import os

ENTRY = "You opened me 14 times tonight hoping new food would spawn, then blamed the same leftover rice — I am a fridge, not a slot machine."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
