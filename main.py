"""Write the one-line review of being human to entry.txt."""

from pathlib import Path

ENTRY = (
    "★★☆☆☆ Came for the free trial, stayed 34 years: the knees expired first, "
    "the manual was just my parents saying 'you'll understand when you're older,' "
    "and cancellation is frowned upon."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert "\n" not in ENTRY
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
