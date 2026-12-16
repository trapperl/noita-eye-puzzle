# noita-eye-puzzle

> **Solved (December 2026).** The eye messages were broken by Chase Brower
> ([camelCase12/noita-brief](https://github.com/camelCase12/noita-brief), 13 Dec 2026) and documented with a
> six-opening derivation by [Amon0x/noita-eyes](https://github.com/Amon0x/noita-eyes). The cipher is an 83-card deck
> shuffled by the game's Park-Miller generator from seed `234899046`; each character is read as the slot of the
> card seen, then the last card is moved into that slot and the deck is perfectly interleaved. The plaintext is
> English: nine numbered question-and-answer lines. `harness/verify_solution.py` is an independent
> re-implementation that decrypts this repository's transcription to all nine messages exactly
> (`results/verify_solution.txt`). The analysis below predates the solution and is kept as a record of what
> statistical fingerprinting could and could not establish.

Statistical fingerprinting of the unsolved Noita eye-glyph cipher. Instead of guessing keys,
this project enciphers real text with candidate cipher machines and compares the resulting
statistics with the nine eye messages. It did not solve the puzzle. It did establish several
constraints that any solution must satisfy and excluded several mechanism families,
including the cut-based deck ciphers that had been the leading candidate.

Read **[FINDINGS.md](FINDINGS.md)** for the results. Highlights:

- Same-position coincidence between unrelated messages is exactly chance: a reused keystream
  over letters is excluded.
- Cut-based (rotating) deck ciphers are excluded: after East 4 and East 5 diverge they
  re-match at 55% for twenty positions, and every rotating mechanism re-matches at 0%.
- Isomorph bijections are never affine mod 83 and never act digit-wise on the base-5 eyes.
- The community's distance-4 significance (z = 4.04) double-counts shared prefixes; the
  deduplicated value is z = 3.65. The tail claims at distances 9 and 17 do not survive.
- The first symbol of each message is outside the cipher.
- A non-rotating deck that moves one card per letter is the only shape not excluded.

## Layout

- `data/` the community trigram transcription (see `data/SOURCES.md` for attribution)
- `harness/structure.py` every model-free number in FINDINGS.md section 2
- `harness/mech*.py`, `resync.py`, `robust.py`, `refine.py`, `joint.py` mechanism families
  and the two fingerprint scorers
- `results/` outputs of every run cited in FINDINGS.md

## Reproduce

Python 3, no third-party packages.

```
cd harness
python3 structure.py                 # section 2 numbers, seconds
sh fetch_corpus.sh                   # English/Finnish plaintext from GITenberg mirrors
python3 mech2.py en nospace          # first family, distance-curve score (~4 min)
python3 resync.py en nospace         # re-match fingerprint
python3 joint.py en nospace          # both fingerprints together (reads ../results/rs_*.txt)
python3 robust.py en nospace         # key-stability of the surviving family
python3 mech3.py en nospace          # second family
python3 mech4.py en nospace          # two-deck family
python3 mech5.py en nospace          # conditional-alphabet family (small-state bound)
gcc -O2 -o sweep sweep.c -lm && ./sweep ../corpus/en.idx ../corpus/en.meta ../corpus/target.txt > ../results/sweep_en.txt
                                     # 565k-config layout sweep (~5 min); run python3 export_corpus.py first
python3 sweep_verify.py en nospace 300   # independent re-scoring of the top sweep configs
python3 perturb.py fi space 60           # match counts after 1/2/4-letter changes vs E1/W1 and E4/E5
pip install ortools && python3 cpsat_search.py synth fi 40 3 7 1 60 300   # CP-SAT key search, synthetic calibration
python3 -I verify_solution.py ../data/noita_eye_data_trigrams.csv ../data/solution_messages.txt   # decrypt with the published cipher
```

Each script takes a language (`en`, `fi`) and `space` or `nospace` for whether the plaintext
keeps word spaces.

## Credits

Trigram transcription and the orthodox reading order are the work of the Noita eye-message
community (see the [Unsolved Puzzles page](https://unsolved-puzzles.github.io/unsolved-puzzles/noita/eye-puzzle.html)
and the repositories by ngraham20 and SirCapybar). Analysis and harness by trapperl with
Claude Code.
