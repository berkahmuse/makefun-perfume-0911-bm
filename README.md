# Parisian Sparkle — 30ml DIY Perfume Spray
[![make.fun](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

[![make.fun rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/berkahmuse/makefun-perfume-0911-bm/rank.svg)](https://make.fun/competitions/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![make.fun reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/berkahmuse/makefun-perfume-0911-bm/reward.svg)](https://make.fun/competitions/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

Entry for the [Coco Mademoiselle Copycat Perfume Recipe Contest](https://make.fun/competitions/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186) on make.fun.

A short, beginner-friendly DIY recipe for a 30ml homemade perfume spray
inspired by the public notes of Coco Mademoiselle — Sicilian orange and
bergamot on top, May rose, jasmine and lychee in the heart, patchouli,
vetiver, vanilla and white musk at the base — with a chilled-lychee twist.
Original inspired-by blend, not affiliated with the brand.

## Run

```sh
python3 -P -s main.py
```

Writes the 768-character recipe to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is unavailable).
The program asserts the nine notes total 6ml (20% of 30ml) and that the
entry stays within the 800-character gate before writing.
