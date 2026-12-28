import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Entry: the fridge's funniest one-line complaint about its owner,
# written in the fridge's first-person voice for the make.fun bounty.
SENTENCE = "It's 2:47 a.m., you've opened me six times, eaten cheese straight off the block like a raccoon in pajamas, and still whispered 'there's nothing to eat' — I'm a fridge, not a magic trick."


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, os.path.basename(OUTPUT_PATH))
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
