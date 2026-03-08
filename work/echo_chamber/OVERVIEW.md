# echo_chamber
- Category: PWN (Low)
- Challenge ID: `chal-kb17pehwu`

## What I did
- Verified format-string primitive (`printf(user_input)`).
- Leaked stack words using positional specifiers `%14$lx`..`%18$lx`.
- Reassembled little-endian words into plaintext flag.

## Why it works
- User-controlled format string reads arbitrary stack values.
- Flag bytes were resident on stack and recoverable as hex words.

## Files
- `solve.py`: stack leak + reconstruction.
