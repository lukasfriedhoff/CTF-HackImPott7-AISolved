# cryptOracle_v3
- Category: CRY (High)
- Challenge ID: `chal-er8iza958`

## What I did
- v3 blocks `enc` from secure memory, but `sig` still permits secure source with user slots.
- Set known key in slot `64`.
- Used `sig` (secure -> user ciphertext) then `dec` with same slot to recover plaintext.
- Read recovered bytes with `rm`.

## Why it works
- Restriction is operation-specific; `sig` remained a usable encryption oracle.
- `dec(sig(P, K), K)` reveals `P` when `K` is attacker-controlled.

## Files
- `solve.py`: uses `sig`+`dec` oracle chain to recover flag.
