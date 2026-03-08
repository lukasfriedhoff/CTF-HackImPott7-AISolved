# 05_LOGIC_Channels
- Category: MSC (Medium)
- Challenge ID: `chal-vlx9q1gur`

## What I did
- Captured multi-channel bus activity (`PORTB` clock + `PORTD` data lanes).
- Sampled data on clock edges and evaluated multiple bit-lane interpretations.
- Used decoded channel candidates and repetition structure to recover the transmitted flag.

## Why it works
- This challenge multiplexes payload across channels; single-pin viewing is insufficient.
- Clock-aligned sampling reconstructs deterministic symbol streams from raw GPIO traces.

## Files
- `solve.py`: clock-edge sampler and bit-lane decoder helper for channelized VCD traces.
