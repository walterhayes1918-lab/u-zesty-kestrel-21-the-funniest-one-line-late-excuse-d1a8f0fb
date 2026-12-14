import os

LINE = (
    "Sorry I'm late — my cat sat on my keys and only moved "
    "after I signed paperwork agreeing she is, legally, the landlord."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
