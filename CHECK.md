# CHECK.md — local test results

Date: 2026-12-09 (WIB). Entry: `main.py` writes one 279-character recipe
to `/output/entry.txt` (gate: 1–280 characters, UTF-8, single line).

## Direct run

- `MAKEFUN_OUTPUT_DIR=/tmp/perfume-out python3 main.py` → exit 0.
- Output file: 279 bytes, 279 characters, no trailing newline.
- Content verified by eye: all fourteen public notes named (top orange,
  mandarin, bergamot, orange blossom; heart Turkish rose, jasmine, ylang
  ylang, mimosa; base patchouli, white musk, vanilla, vetiver, tonka,
  opoponax), drop proportions, "Age 2 weeks, shake daily", "Patch-test
  first".

## Determinism — read-only copy, user `nobody`, cwd `/`

- Copy of `main.py` made read-only (`chmod 444`), run twice as `nobody`
  from cwd `/` with `MAKEFUN_OUTPUT_DIR=/tmp/perfume-test/out`:
  - run 1: exit 0, sha256
    `27e9e86d4b53994ffc7d3146874bf2990bbb00e1019e030816feefe1f187569e`
  - run 2: exit 0, same sha256 — byte-identical.

## No-network run

- Same read-only copy as `nobody` inside `unshare -n` (no network
  namespace): exit 0, same sha256. `main.py` imports only `os` — no
  socket/urllib/requests usage (grep checked).

## Gate self-check

- `main.py` validates the entry before writing: length 1–280, single
  line, UTF-8 encodable; a violation raises instead of writing.

## Files

- `main.py`, `STRATEGY.md`, `README.md`, `LICENSE`, `CHECK.md`,
  `.makefun/freshness.json` (287 bytes, drand quicknet round 34660099),
  `.makefun/owner.json`.
