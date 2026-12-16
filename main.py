import os

LINE = (
    "it's 3am. you said 'just water' and ate shredded cheese over the sink "
    "like a raccoon with a lease. i saw. i'm always awake."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
