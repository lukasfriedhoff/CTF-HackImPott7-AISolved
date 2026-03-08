# smashMe
- Category: PWN (Low)
- Challenge ID: `chal-qknjz3s78`

## What I did
- Used provided source to identify stack overflow in base64 decoder target buffer.
- Computed offset to return address (`88` bytes).
- Built ret2win chain with alignment `ret` gadget then `print_flag`.
- Sent payload as base64 over netcat service.

## Why it works
- Decoder writes beyond 64-byte stack buffer into saved RIP.
- Redirecting control flow to hidden win function prints argv flag.

## Files
- `solve.py`: builds and sends base64 ROP payload.
