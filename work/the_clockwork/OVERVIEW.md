# the_clockwork
- Category: REV (Medium)
- Challenge ID: `chal-fvvnprfrp`

## What I did
- Disassembled the binary and extracted all 32 transform functions plus the `calculate_gears` coupling.
- Parsed the 32 target constants used in final verification.
- Solved the linear gear system and inverted each per-position transform over byte domain.
- Recovered final valid input:
  - `{flag: s1mpl3_m4th_but_h4rd_k3y}`

## Why it works
- Verification is deterministic and fully invertible when split into:
  - local per-character transforms
  - linear neighbor coupling (`x[i] + 2*x[i+1]`)
- This turns the challenge into finite-domain inversion plus linear algebra.

## Files
- `solve.py`: emits recovered flag and optionally validates it against the live service.
