"""Write one funny excuse for wearing pajamas all day to /output/entry.txt."""

import os

# The joke, sharpened: the jeans remember lunch; the pajamas forgive it.
# Structure: jeans = memory and judgment; pajamas = elastic-waistband payoff.
LINE = (
    "My jeans saw what I had for lunch and refuse to close, so I'm "
    "relying on the pajamas: no memory, no judgment, just an elastic waistband."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
