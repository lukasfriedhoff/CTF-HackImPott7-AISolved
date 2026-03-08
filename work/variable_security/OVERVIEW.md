# variable_security
- Category: CRY (Medium)
- Challenge ID: `chal-9ppbiqs6i`

## What I did
- Used the `key_len` parameter as an oracle.
- For each length `k`, brute-forced byte `k` by matching server HMAC for fixed message.
- Recovered full 32-byte secret key, which is the flag.

## Why it works
- Service signs with the first `k` bytes of secret key.
- HMAC output uniquely identifies each prefix byte when prefix is known.

## Files
- `solve.py`: iterative HMAC prefix recovery.
