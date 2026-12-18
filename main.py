import os

ENTRY = (
    "Final ruling: you're all right, I'm screenshotting this thread "
    "for evidence, and court adjourns until someone brings snacks."
)


def main() -> None:
    assert len(ENTRY) <= 280 and len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
