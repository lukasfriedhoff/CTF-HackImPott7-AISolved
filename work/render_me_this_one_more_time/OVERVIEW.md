# render_me_this_one_more_time
- Category: WEB (High)
- Challenge ID: `chal-4bfnti2rw`

## What I did
- Enumerated Jinja subclass list to locate `subprocess.Popen` index dynamically.
- Built payload using index-based MRO traversal (no blocked keywords needed in payload text).
- Executed `cat /app/f*` and extracted flag.

## Why it works
- Blacklist blocks many names, but object graph traversal is still available.
- Index-based access avoids forbidden substrings while still reaching command execution.

## Files
- `solve.py`: index discovery + final payload.
