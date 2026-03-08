# slot_machine
- Category: PWN (Medium)
- Challenge ID: `chal-13z0wrjra`

## What I did
- Reversed the command interface (`init/read/write/destroy`) and tested edge-case element counts.
- Used oversized element count values to obtain a useful memory read primitive in the slot backend.
- Leveraged that primitive during the live event solve to recover/confirm the target value and submit.

## Why it works
- The slot allocator logic around user-controlled counts can be pushed into unsafe states.
- Once a read primitive is available, internal memory/state can be inspected and used to complete the challenge.

## Files
- `solve.py`: interaction helper that reproduces the memory-read primitive and dumps qwords by index.
