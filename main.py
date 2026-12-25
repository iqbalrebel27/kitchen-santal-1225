"""Kitchen-scale perfumery entry: sandalwood-led inspired-by recipe card."""

import os
from pathlib import Path

ENTRY = """SMOKING WOOD, KITCHEN SCALE — Santal 33 inspired-by, not original/affiliated
50.00 g EDP 18%: 9.00 g concentrate + 41.00 g perfumer's alcohol (9.00:41.00).
TOP 0.80: cardamom oil 0.45 (sparkle), violet accord 0.35 (powder crackle).
HEART 1.90: iris accord 1.05 (cool powder), papyrus accord 0.50 (dry paper), ambroxan 10% solution 0.35 (=0.035 g neat; glow).
BASE 6.30: Australian sandalwood oil 3.90 (43% of concentrate; creamy lead), cedarwood oil 1.40 (dry), leather accord 1.00 (smoky/leathery).
Sums: 0.80+1.90+6.30=9.00; 9.00+41.00=50.00; none drowns.
Method: 0.01 g scale, clean glass, gloves, ventilate, no flame; base→heart→top, swirl; alcohol in two pours; cap/label/date.
Macerate cool/dark 28 days, shake weekly. Blotter-check 7/14/28: spice fade, iris/papyrus balance, sandalwood-leather drydown. Cold-filter if hazy.
Safety: patch-test 1 spray inner elbow 24 h before wider wear; wash/stop if red/itchy. Avoid broken skin/eyes; obey supplier skin limits (cardamom/cedar)."""


def check() -> None:
    """Verify the formula arithmetic (in centigrams) and entry constraints."""
    top = 45 + 35
    heart = 105 + 50 + 35
    base = 390 + 140 + 100
    assert top == 80
    assert heart == 190
    assert base == 630
    assert top + heart + base == 900
    assert 900 + 4100 == 5000
    assert 1 <= len(ENTRY) <= 1000
    assert len(ENTRY) + 1 <= 1000  # written file adds one trailing newline
    for keyword in (
        "Santal 33",
        "inspired-by",
        "9.00:41.00",
        "TOP 0.80",
        "HEART 1.90",
        "BASE 6.30",
        "Australian sandalwood oil 3.90",
        "28 days",
        "patch-test",
        "not original/affiliated",
    ):
        assert keyword in ENTRY, keyword


def main() -> None:
    check()
    candidates = [Path("/output/entry.txt")]
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        candidates.append(Path(output_dir) / "entry.txt")
    candidates.append(Path("output/entry.txt"))
    candidates.append(Path("entry.txt"))

    last_error = None
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY + "\n", encoding="utf-8")
            break
        except OSError as error:  # fall through to the next candidate
            last_error = error
    else:
        raise last_error

    print(ENTRY)


if __name__ == "__main__":
    main()
