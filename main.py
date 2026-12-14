import os

ENTRY = (
    "Coco by Numbers: 12-10-8. This afternoon, make 10ml in its spray bottle; "
    "no beaker, no lab. 1) Add 8.5ml perfumer's alcohol (or 190-proof vodka). "
    "2) TOP 12 drops: Sicilian orange 7 + FCF bergamot 5. "
    "3) HEART 10: May rose 4 + jasmine 3 + lychee 3. "
    "4) BASE 8: patchouli 2 + vetiver 2 + vanilla 2 + white musk 2. "
    "Use hobby fragrance/essential oils. 5) Cap, shake 10 seconds, rest 30 minutes. "
    "Sums: 12+10+8=30 drops=1.5ml; 1.5+8.5=10ml, 15%. Patch-test first. "
    "Spray paper, wait 15 minutes, then 2 sprays on skin; do not rub. "
    "Minute 0 orange sparkle, minute 15 rose-lychee turn, minute 60 vanilla-musk dry-down."
)

TOP = {"Sicilian orange": 7, "FCF bergamot": 5}
HEART = {"May rose": 4, "jasmine": 3, "lychee": 3}
BASE = {"patchouli": 2, "vetiver": 2, "vanilla": 2, "white musk": 2}


def check_sums():
    top, heart, base = sum(TOP.values()), sum(HEART.values()), sum(BASE.values())
    assert (top, heart, base) == (12, 10, 8), (top, heart, base)
    drops = top + heart + base
    assert drops == 30
    oil_ml = drops * 0.05
    assert abs(oil_ml - 1.5) < 1e-9
    assert abs(oil_ml + 8.5 - 10.0) < 1e-9
    assert abs(oil_ml / 10.0 * 100 - 15.0) < 1e-9
    return drops


def check_cap_and_notes():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == len(ENTRY)
    for note in list(TOP) + list(HEART) + list(BASE):
        assert note.lower() in ENTRY.lower(), note
    assert "patch-test" in ENTRY.lower()
    assert "afternoon" in ENTRY.lower()
    return len(ENTRY)


def main():
    check_sums()
    check_cap_and_notes()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
