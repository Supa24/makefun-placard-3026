"""Placard from 3026 — entrypoint.

Writes the museum placard (one line) to the entry output file.
"""
import os

# The placard: one museum label, a thousand years early.
LINE = (
    "Cat. 3026.114 — Seating Unit ('The Chair'), c. 2026. Though built for sitting, "
    "it served exclusively as a wardrobe for garments neither clean nor dirty; "
    "no record exists of anyone ever sitting on it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
