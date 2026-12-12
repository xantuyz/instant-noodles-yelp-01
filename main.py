import os
import sys
from pathlib import Path

LINE = (
    "I'm his third packet this week, boiled at 2am beside an assignment "
    "due at nine: one star for the planning, four stars because he "
    "apologized to me before the kettle clicked off."
)


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path("/output")


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only whitespace"
    assert LINE == LINE.strip() and "  " not in LINE, "entry spacing must be clean"

    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
