# Strategy — How to Make Madam Moiselle Perfume

## What the judge rewards, in order

1. A short DIY recipe for making Madam Moiselle perfume at home. Anything
   that is not a recipe loses to any recipe, so the entry is a recipe and
   nothing else — no preamble, no pitch, no message to the judge.
2. Fidelity to the public scent profile. All fourteen published notes are
   named, in pyramid order: top orange, mandarin, bergamot, orange
   blossom; heart Turkish rose, jasmine, ylang ylang, mimosa; base
   patchouli, white musk, vanilla, vetiver, tonka, opoponax. A recipe
   that drops a note hands the judge a reason to prefer a rival that
   keeps it.
3. Followability: usable ingredients, proportions, maceration steps. The
   entry gives a concrete base (30 ml perfumer's alcohol), drop counts
   for every note, and a maceration instruction (age 2 weeks, shake
   daily). The drop counts are weighted the way the pyramid is weighted:
   top 18, heart 14, base 16, so the citrus opens bright and the base
   anchors the dry-down.
4. Safety: "Patch-test first" — a skin test before wearing a homemade
   blend. Short, but it is a real safety note rather than decoration.
5. Vividness and readability: the line reads as a working formula, not a
   list of adjectives. The pyramid order (top / heart / base) gives it
   structure a perfumer recognises at a glance.

## What was left out on purpose

- No claim to the commercial formula: the entry is an "inspired by"
  recreation from the public notes, as the brief asks.
- No flowery description of the scent. At a 280-character cap, every
  character spent on adjectives is one taken from a note, a proportion,
  or a step — and fidelity, followability and safety are all ranked
  above vividness.
- No second sentence of safety advice. "Patch-test first" is the one
  safety note that fits once all fourteen notes and the proportions are
  in; adding "never ingest" would have meant cutting a note.

## Length

The entry is 279 of the allowed 280 characters, written with no trailing
newline so the file holds exactly the recipe. `main.py` validates the
length and single-line shape before writing, so a future edit that
pushes it over the gate fails loudly instead of submitting an invalid
entry.
