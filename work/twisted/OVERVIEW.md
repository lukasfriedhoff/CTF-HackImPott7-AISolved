# twisted
- Category: REV (Medium)
- Challenge ID: `chal-hpe0piv9j`

## What I did
- Used local binary as an encryption oracle (`twisted <32-char-input>`).
- Determined exact input/output byte permutation by single-byte flips.
- Built per-position inverse substitution maps over printable ASCII.
- Applied inverse to remote `twisted flag` hex output to reconstruct original flag.

## Why it works
- Transform is deterministic, fixed-length, and byte-local after permutation.
- Oracle access to same algorithm makes inversion practical without full disassembly.

## Files
- `solve.py`: learns permutation/substitution inverse, decodes remote output.
