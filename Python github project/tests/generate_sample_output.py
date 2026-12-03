"""Regenerate tests/sample_output.txt from the built-in demonstration mode."""

import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from contact_management_system import run_demo  # noqa: E402

buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    print("CONTACT MANAGEMENT SYSTEM - TEST CASE DEMONSTRATION")
    print("Author: Zaid Shafqut | RUID: RU-26-02560 | PS No: 8")
    run_demo()

output = ROOT / "tests" / "sample_output.txt"
output.write_text(buffer.getvalue(), encoding="utf-8")
print(f"Written: {output}")
