import os

TEXT = (
    "At 9:03 you told Priya the outage fix was yours; my commit says 2:14 a.m. "
    "and your DM asks what a rollback is — keep the promotion speech, HR gets both "
    "when my bonus reads $0."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
