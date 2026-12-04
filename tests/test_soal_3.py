import pytest

from helpers import find_number, run_program

FOLDER = "soal_3_collatz"

def report(inputs, output, expected):
    pytest.fail(
        f"\nInput    : {inputs}"
        f"\nOutputmu : {output.strip()!r}"
        f"\nHarusnya : {expected}",
        pytrace=False,
    )


@pytest.mark.parametrize(
    "n, steps, peak",
    [
        (6, 8, 16),
        (7, 16, 52),
        (1, 0, 1),
        (2, 1, 2),
        (3, 7, 16),
        (12, 9, 16),
        (16, 4, 16),
        (19, 20, 88),
        (27, 111, 9232),
        (97, 118, 9232),
        (837799, 524, 2974984576),
    ],
)
def test_steps_and_peak(n, steps, peak):
    output = run_program([n])
    got_steps = find_number("steps", output)
    got_peak = find_number("peak", output)
    if got_steps != steps or got_peak != peak:
        report([n], output, f"steps = {steps} dan peak = {peak}")


@pytest.mark.parametrize("n", [0, -1, -5, -100])
def test_invalid(n):
    output = run_program([n])
    lowered = output.lower()
    if "invalid" not in lowered or "steps" in lowered or "peak" in lowered:
        report([n], output, '"invalid" saja, tanpa steps dan peak')
