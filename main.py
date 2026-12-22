"""Write one single-sentence excuse for leaving someone on read."""

import os

LINE = (
    "Sorry, I read it and drafted a reply so perfect I got intimidated "
    "by my own standards, then spent three days workshopping 'haha yeah' "
    "like it was a wedding speech."
)


assert 1 <= len(LINE) <= 240
assert LINE.endswith(".") and LINE.count(".") == 1


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
