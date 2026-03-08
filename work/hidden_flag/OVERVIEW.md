# hidden_flag
- Category: WEB (Low)
- Challenge ID: `chal-zkhr4ji8i`

## What I did
- Enumerated obvious static file locations.
- Found direct flag exposure at `/files/flag.txt`.
- Submitted returned value.

## Why it works
- The main SPA route returns index for most paths, but `/files/` serves real static files.
- Flag was unintentionally exposed there.

## Files
- `solve.py`: fetches `/files/flag.txt` and extracts flag.
