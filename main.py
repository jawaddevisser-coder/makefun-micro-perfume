"""How to Make Madam Moiselle Perfume — make.fun micro entry.

Writes one short DIY recipe for an "inspired by" Madam Moiselle perfume
to /output/entry.txt. Standard library only, no network, no randomness:
the output is the same on every run.
"""

import os

# The recipe in one line, 279 characters. Every public note is named, in
# pyramid order, with drops per 30 ml of perfumer's alcohol: top 18 drops
# of bright citrus and orange blossom, heart 14 drops of rose, jasmine,
# ylang ylang and mimosa, base 16 drops of patchouli, vetiver, tonka,
# vanilla, opoponax and white musk. Two weeks of maceration with a daily
# shake lets the base notes settle; the patch test is the safety note.
ENTRY = (
    "Madam Moiselle: in 30ml perfumer's alcohol mix top 6 bergamot, "
    "5 orange, 4 mandarin, 3 orange blossom; heart 5 Turkish rose, "
    "4 jasmine, 3 ylang ylang, 2 mimosa; base 4 patchouli, 3 vetiver, "
    "2 tonka, 2 vanilla, 2 opoponax, 3 white musk. "
    "Age 2 weeks, shake daily. Patch-test first."
)


def _validate(text):
    """Keep the entry inside the competition gate: 1-280 chars, one line."""
    if not 1 <= len(text) <= 280:
        raise ValueError("entry is %d characters, gate allows 1-280" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def _candidates():
    """Output locations, in the order they are tried."""
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    paths.append(os.path.join(here, "entry.txt"))
    return paths


def main():
    _validate(ENTRY)
    seen = set()
    last_error = None
    for path in _candidates():
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(ENTRY)
            return 0
        except OSError as exc:
            last_error = exc
    raise SystemExit("could not write entry.txt: %s" % last_error)


if __name__ == "__main__":
    raise SystemExit(main())
