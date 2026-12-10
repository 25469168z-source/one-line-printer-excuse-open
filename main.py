# The Printer Excuse Open - original printer excuse
import os

EXCUSE = "The printer only ever runs out of ink, paper, and courage in the exact thirty seconds between me hitting print and my boss asking for the report."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()

# Ink, paper, courage: the printer loses all three at once, right on deadline.
