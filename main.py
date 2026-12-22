import os

ENTRY = (
    "Sorry, I read your text in the elevator, rehearsed a perfect reply "
    "for six floors, then stepped out and left it still going up without me."
)


def main():
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
