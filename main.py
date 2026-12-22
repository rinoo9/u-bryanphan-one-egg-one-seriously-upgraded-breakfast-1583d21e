import os


ENTRY = (
    "Fry one egg in a spoonful of chili crisp, baste till the edges lace and "
    "shatter and the yolk stays jammy, then spoon the garlicky oil over "
    "every bite: done in 3 minutes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
