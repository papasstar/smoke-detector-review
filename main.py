"""Write the smoke detector's one-star review to the entry file."""
from pathlib import Path

REVIEW = (
    "★☆☆☆☆ Garlic bread arrived as charcoal, the chicken as evidence; "
    "I screamed until the windows opened themselves."
)

if __name__ == "__main__":
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(REVIEW, encoding="utf-8")
