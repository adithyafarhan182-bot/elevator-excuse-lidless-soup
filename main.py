"""Write the elevator's one-line excuse to /output/entry.txt."""

import os

# The elevator speaks for itself: a specific passenger, a specific
# grievance (lidless soup, blamed stops), and the revenge saved for
# the back half of the line.
EXCUSE = (
    "I stopped between 8 and 9 because 8A rides every Friday with "
    "lidless tomato soup and blames my 'sudden stops' — so I gave "
    "her one worth reviewing."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
