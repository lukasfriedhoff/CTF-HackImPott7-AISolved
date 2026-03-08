# 02_Logic_moin!
- Category: MSC (Low)
- Challenge ID: `chal-jcwafmbpg`

## What I did
- Captured the single-channel signal output on `PORTB` (bit 3) and exported VCD.
- Measured pulse and gap timings to reconstruct the encoded, lossy stream.
- Applied the challenge-provided mask `HIP{.4..._0.._....}` to recover the final valid flag string.

## Why it works
- This challenge intentionally dropped bits, so direct decode is incomplete.
- Timing analysis still preserves enough structure to map candidate characters and resolve ambiguity with the provided format mask.

## Files
- `solve.py`: pulse-duration analyzer for the captured one-wire signal used in reconstruction.
