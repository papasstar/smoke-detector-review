import os

LINE = "★☆☆☆☆ Garlic bread arrived as charcoal, the chicken as evidence; I screamed until the windows opened themselves."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
