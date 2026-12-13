"""Parisian Sparkle: a 30ml inspired-by DIY perfume spray.

Writes the recipe to /output/entry.txt for the make.fun grader,
falling back to a local output folder when /output is unavailable.
"""
import os

LINES = [
    "Parisian Sparkle \u2014 30ml DIY spray, chilled-lychee twist (inspired-by, not affiliated)",
    "You need: 30ml glass spray bottle, small funnel, fragrance oils, perfumer's alcohol (or 190-proof vodka).",
    "Fragrance blend 6ml (20%): TOP Sicilian orange 1.2ml (20%), bergamot 0.9ml (15%). HEART May rose 0.9ml (15%), jasmine 0.75ml (12.5%), lychee 0.45ml (7.5%). BASE patchouli 0.6ml (10%), vetiver 0.3ml (5%), vanilla 0.45ml (7.5%), white musk 0.45ml (7.5%).",
    "Mix base, then heart, then top in the bottle; add 24ml alcohol, shake 30 seconds. Rest dark 48 hours, shaking daily \u2014 ready to wear, smoother after a week.",
    "Tune: sweeter +2 drops vanilla; fresher +2 drops bergamot; too strong, add 2ml alcohol.",
    "Safety: patch-test first, avoid eyes/broken skin, flammable \u2014 keep from flame.",
]


# Millilitres per note, in recipe order; must total the 6ml blend.
NOTE_ML = [1.2, 0.9, 0.9, 0.75, 0.45, 0.6, 0.3, 0.45, 0.45]


def main():
    assert abs(sum(NOTE_ML) - 6.0) < 1e-9, "notes must total 6ml (20% of 30ml)"
    text = "\n".join(LINES) + "\n"
    assert 1 <= len(text) <= 800, f"entry must be 1-800 chars, got {len(text)}"
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
