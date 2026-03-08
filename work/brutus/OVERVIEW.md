# brutus
- Category: CRY (Low)
- Challenge ID: `chal-rl1h0k71a`

## What I did
- Recognized a Caesar-style ciphertext in the prompt text.
- Tested shifts and found shift `18` decodes `xdsy` -> `flag` and message -> `Caesar_Et_Brutus_Amici_Fidi`.
- Submitted `{flag: Caesar_Et_Brutus_Amici_Fidi}`.

## Why it works
- The challenge text hints Caesar explicitly.
- Shift 18 produces meaningful Latin phrase and valid flag wrapper.

## Files
- `solve.py`: decoder and optional submit.
