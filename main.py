import os

LINE = "Cat. 3026.114 — Seating Unit ('The Chair'), c. 2026. Though built for sitting, it served exclusively as a wardrobe for garments neither clean nor dirty; no record exists of anyone ever sitting on it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
