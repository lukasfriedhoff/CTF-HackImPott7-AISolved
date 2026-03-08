# cryptOracle_v1
- Category: CRY (Low)
- Challenge ID: `chal-umig2fibp`

## What I did
- Sent direct secure-memory read command: `rm 0x10000 64`.
- Parsed returned hex bytes and decoded null-terminated flag string.

## Why it works
- v1 memory isolation is broken: `rm` can read secure range directly.

## Files
- `solve.py`: sends read command and decodes flag bytes.
