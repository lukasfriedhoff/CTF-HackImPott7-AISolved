# 04_Logic_FREQUENCIES
- Category: MSC (Medium)
- Challenge ID: `chal-28btiuiwo`

## What I did
- Captured firmware output while the TX pin was repurposed for frequency signaling.
- Extracted the repeated symbol pattern (`HdH`, `IdI`, `PdP`, ...) from the log stream.
- Reconstructed the encoded flag string from the symbol channel.

## Why it works
- The output intentionally piggybacks characters into a frequency/symbol representation.
- The trace keeps enough structure to deterministically rebuild the transmitted token.

## Files
- `solve.py`: parses the symbolized log stream and reconstructs the flag token.
