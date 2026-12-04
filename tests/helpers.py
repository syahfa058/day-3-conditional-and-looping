"""Fungsi bantu untuk menjalankan main.py milik kamu dan membaca outputnya.

Kamu TIDAK perlu mengubah file ini.
"""
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
NUMBER = r"-?\d+(?:\.\d+)?"


def run_program(folder, inputs, timeout=5):
    """Jalankan <folder>/main.py, ketikkan `inputs` satu per baris, kembalikan outputnya."""
    script = ROOT / folder / "main.py"
    typed = "".join(f"{value}\n" for value in inputs)
    result = None
    try:
        result = subprocess.run(
            [sys.executable, str(script)],
            input=typed,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        pass

    if result is None:
        pytest.fail(
            f"\nInput  : {list(inputs)}\n"
            f"Programmu berjalan lebih dari {timeout} detik. "
            "Kemungkinan terjadi infinite loop - cek kondisi berhenti loop-mu.",
            pytrace=False,
        )

    if result.returncode != 0:
        error_line = result.stderr.strip().splitlines()[-1] if result.stderr.strip() else "-"
        pytest.fail(
            f"\nInput  : {list(inputs)}\n"
            f"Programmu berhenti karena error:\n  {error_line}",
            pytrace=False,
        )
    return result.stdout


def fail(inputs, output, expected):
    pytest.fail(
        f"\nInput    : {list(inputs)}"
        f"\nOutputmu : {output.strip()!r}"
        f"\nHarusnya : {expected}",
        pytrace=False,
    )


def find_number(pattern_prefix, output):
    """Cari angka setelah label, contoh label 'average' pada 'average = 2.0'."""
    match = re.search(rf"{pattern_prefix}\s*=\s*({NUMBER})", output, re.IGNORECASE)
    return float(match.group(1)) if match else None


def last_number(output):
    numbers = re.findall(NUMBER, output)
    return float(numbers[-1]) if numbers else None

