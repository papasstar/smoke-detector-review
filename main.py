"""Save the smoke detector's restaurant review as the entry output."""

from pathlib import Path


def main() -> None:
    entry_path = Path("/output/entry.txt")
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    entry_path.write_text(
        "★☆☆☆☆ Garlic bread arrived as charcoal, the chicken as evidence; I screamed until the windows opened themselves.",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
