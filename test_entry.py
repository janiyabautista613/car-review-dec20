"""Gate checks for the one-line entry: 1-120 UTF-8 characters, one line."""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import LINE  # noqa: E402


def test_line_within_limit() -> None:
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    LINE.encode("utf-8")  # must be valid UTF-8 text


def test_program_writes_entry_file() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, "-P", "-s", "main.py"],
            check=True,
            env=env,
            cwd=os.path.dirname(os.path.abspath(__file__)),
        )
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
            written = fh.read()
    assert written == LINE
    assert 1 <= len(written) <= 120


if __name__ == "__main__":
    test_line_within_limit()
    test_program_writes_entry_file()
    print(f"OK: {len(LINE)} characters (limit 120)")
    print(LINE)
