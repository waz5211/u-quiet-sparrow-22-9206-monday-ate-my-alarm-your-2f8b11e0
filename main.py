import os

LINE = "Sorry I'm late — my alarm went off, I answered it like a phone call, said 'wrong number,' and hung up on Monday."

def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
