# false_flags
- Category: REV (Low)
- Challenge ID: `chal-zs1unoosr`

## What I did
- Extracted all embedded `{flag: ...}` strings from the binary.
- Tested each candidate against the local challenge binary.
- Identified the only accepted one and submitted it.

## Why it works
- The binary contains many decoy flags but still validates one true value at runtime.
- Dynamic check against local binary avoids manual RE overhead.

## Files
- `solve.py`: candidate extraction + local validation.
