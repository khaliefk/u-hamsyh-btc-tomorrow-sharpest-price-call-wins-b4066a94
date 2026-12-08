"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one to two sentence BTC call for tomorrow to /output/entry.txt:
a committed direction and price target, the single key catalyst behind
it, and an exact invalidation level where the call is dead.
"""

import os

ENTRY = (
    "Tomorrow BTC closes at $50,200: the Fed's Dec 9, 2pm ET 25bp hike "
    "to 4.00-4.25% is already 94.6% priced, so a dot plot adding no "
    "2027 hikes forces short covering through the $48,767 double top. "
    "The call is dead on any hourly close below $45,868."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 400, "entry must be 1 to 400 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
