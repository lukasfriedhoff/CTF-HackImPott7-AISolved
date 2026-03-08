# cryptOracle_v2
- Category: CRY (Medium)
- Challenge ID: `chal-tsf0xzi0o`

## What I did
- Set writable key slot `64` with known key.
- Encrypted secure memory block into user memory (`enc` allowed secure src).
- Immediately decrypted ciphertext with same key back into user memory.
- Read plaintext bytes via `rm`.

## Why it works
- Even with direct `rm` blocked on secure region, oracle permits secure->user transform.
- `dec(enc(P, K), K) = P` leaks plaintext flag.

## Files
- `solve.py`: slot setup, enc/dec chain, plaintext reconstruction.
