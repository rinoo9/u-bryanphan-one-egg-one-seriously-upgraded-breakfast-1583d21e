import os

ENTRY = (
    "Fry one egg in foaming butter over a lacy parmesan crisp: "
    "the edges shatter, the yolk stays molten and jammy, and salty "
    "cheese melts into every golden bite: pure bistro bliss."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
