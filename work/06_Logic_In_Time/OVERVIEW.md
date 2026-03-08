# 06_Logic_In_Time
- Category: MSC (High)
- Challenge ID: `chal-rca8sip70`

## What I did
- Captured pulse train from the timing channel (pin 13 / `PORTB` bit 5).
- Converted edge distances into normalized timing units.
- Reconstructed encoded symbols from pulse lengths and inter-pulse gaps to recover the final flag.

## Why it works
- The challenge encodes information in time, not just logic level.
- Accurate edge timing and unit normalization is sufficient to decode symbols deterministically.

## Files
- `solve.py`: timing-trace analyzer for pulse-width and gap reconstruction.
