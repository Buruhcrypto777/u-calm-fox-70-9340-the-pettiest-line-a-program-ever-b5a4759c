"""Write the pettiest line a program ever delivered to /output/entry.txt."""

import os

LINE = (
    "My email app marked my own wedding invitation as spam, "
    "then unsubscribed me from my own wedding."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    text = LINE + "\n"
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
