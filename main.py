import os

LINES = [
    "Spread mayo outside 2 sourdough slices, pile in 60g grated",
    "sharp cheddar and Gruyère, grill dry on low 4 min per side till",
    "deep gold; trick: lid on last minute so centre melts before crust burns.",
]


def main():
    text = " ".join(LINES)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
