# shared_state_of_mind
- Category: WEB (Medium)
- Challenge ID: `chal-yozd2x0uq`

## What I did
- Read source and found global `checkPassed` race in `worker.go`.
- Created same-session high-concurrency mixed requests:
  - benign `?file=worker.go`
  - forbidden `?file=flag.txt`
- Won race and retrieved forbidden file content.

## Why it works
- `checkPassed` is shared mutable global without synchronization.
- Concurrent requests can flip value between check and read.

## Files
- `solve.py`: race harness with shared cookie and parallel requests.
