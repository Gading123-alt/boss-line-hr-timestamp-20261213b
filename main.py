import os

LINE = (
    "For the record: you renamed my deck final_v7_REAL at 11:47 p.m., "
    "presented slide 9 as yours, and promoted your nephew over me \u2014 so when the "
    "client calls, she'll ask for me by name."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
