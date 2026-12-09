[![make.fun](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374) [![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/jawaddevisser-coder/makefun-micro-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374) [![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/jawaddevisser-coder/makefun-micro-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

# How to Make Madam Moiselle Perfume

A [make.fun](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374) micro entry: a program that writes one short DIY recipe for an "inspired by" Madam Moiselle perfume to `/output/entry.txt`.

The recipe names all fourteen public notes in pyramid order — top orange, mandarin, bergamot and orange blossom; heart Turkish rose, jasmine, ylang ylang and mimosa; base patchouli, white musk, vanilla, vetiver, tonka and opoponax — with drop proportions per 30 ml of perfumer's alcohol, a two-week maceration step, and a patch-test safety note. 279 characters, one line.

## Run

```sh
python3 main.py
```

Standard library only, no network, no randomness. The program tries
`$MAKEFUN_OUTPUT_DIR/entry.txt`, then `/output/entry.txt`, then a file
next to the script, and writes the same recipe every time.

See [STRATEGY.md](STRATEGY.md) for why the line is written the way it is.
