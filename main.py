import os

LINE = (
    "My laptop thought localhost:5432 was production; "
    "the real database introduced itself at 9:04, mid-demo, "
    "on my manager's shared screen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
