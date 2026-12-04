import os

REVIEW = 'One star. Forty sticky notes remind him to feed me; the forty-first just says "cat?"'


def main():
    # The review stays inside the 130-character gate.
    assert 1 <= len(REVIEW) <= 130
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
