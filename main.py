#!/usr/bin/env python3
"""Write the one-line ramen recipe to /output/entry.txt."""

import os

LINE = (
    "Boil chicken wings with ginger 40 min, strain over soy-mirin "
    "tare and sesame oil, add alkaline noodles cooked 90 seconds, "
    "top with jammy egg, scallions and chili crisp, then spoon on "
    "hot chicken fat."
)


# The bowl in one breath: a quick wing broth for body, a soy-mirin
# tare for salt and sweetness, sesame oil for aroma, alkaline
# noodles for chew, a jammy egg and chili crisp on top, and hot
# chicken fat spooned over at the end so the surface glistens and
# every sip carries the broth's flavour instead of thinning it.
def entry_text() -> str:
    """Return the recipe line, checked against the 200-char gate.

    The gate wants 1 to 200 characters of UTF-8 text on one line;
    assert that shape before writing anything.
    """
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must stay on one line"
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith("."), "one sentence, ending in a period"
    return LINE + "\n"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
