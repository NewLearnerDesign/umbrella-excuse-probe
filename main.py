import os

SENTENCE = (
    "I flipped inside-out on purpose: you left me dripping on a bus seat "
    "last Tuesday, so today the rain gets to ride home on you."
)


def main():
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
