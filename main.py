import os
from pathlib import Path

ENTRY = "At 6:47 p.m. Friday you renamed my mother's funeral 'a scheduling conflict,' promoted your nephew Monday, then asked for loyalty—check the all-hands chat: I resigned live."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
