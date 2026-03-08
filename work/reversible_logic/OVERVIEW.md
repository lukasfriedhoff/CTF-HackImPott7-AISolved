# reversible_logic
- Category: CRY (Low)
- Challenge ID: `chal-my388sle6`

## What I did
- Sent controlled plaintext (`A...A`) to the service.
- Service returns XOR ciphertext in hex.
- Computed `key = ciphertext XOR 0x41` for every byte.
- Key itself is the flag string.

## Why it works
- The service uses XOR with hidden key and lets us choose plaintext.
- Chosen-plaintext on XOR immediately reveals key bytes.

## Files
- `solve.py`: pulls ciphertext and reconstructs flag.
