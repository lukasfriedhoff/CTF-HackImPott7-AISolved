# g_force
- Category: PWN (High)
- Challenge ID: `chal-lvgf2lrdz`

## What I did
- Enumerated VM instruction set and runtime behavior (`help/info/ram/debug/execute`).
- Reversed the VM/JIT binary to identify sandbox assumptions and host interaction surfaces.
- Built and ran crafted instruction sequences to reach the live-event exploit path and recover the flag.

## Why it works
- The challenge relies on custom VM/JIT isolation that can be broken with carefully structured VM programs.
- Once isolation fails, host memory/state becomes reachable and the flag can be extracted.

## Files
- `solve.py`: VM interaction harness used for scripted instruction execution and state inspection.
