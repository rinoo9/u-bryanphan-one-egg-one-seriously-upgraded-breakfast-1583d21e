import os

ENTRY = (
    "Scatter 2 tbsp grated Parmesan in a hot dry pan, crack one egg "
    "onto the cheese and lid 90 seconds, no flipping: a lacy golden "
    "crust, jammy yolk, salty crunch in every bite."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
