# gatekeeper
- Category: REV (High)
- Challenge ID: `chal-up8k8744q`

## What I did
- Reversed the verification binary to model its gate logic and candidate constraints.
- Used scripted candidate testing against the live service (`LED is ON/OFF`) for validation.
- Recovered the exact input that closes the simulated circuit and solves the challenge.

## Why it works
- The gate network is deterministic; once reconstructed, the valid input is unique.
- The remote binary acts as a clean oracle for candidate verification.

## Files
- `solve.py`: candidate checker/wordlist runner for automated gatekeeper validation.
