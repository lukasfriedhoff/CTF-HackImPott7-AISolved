# shodan_exposed_my_secrets
- Category: MSC (Low)
- Challenge ID: `chal-xguigt2nw`

## What I did
- Accessed the local IP camera web interface at `http://192.168.1.128/`.
- Inspected the returned HTML source instead of the rendered page.
- Extracted the leaked flag from an HTML comment:
  - `{flag: your_ipcam_was_on_shodan}`

## Why it works
- The camera page leaked sensitive data directly in a server-side HTML comment.
- Comments are not visible in the UI but are sent to every client and trivially recoverable.

## Files
- `solve.py`: fetches camera HTML and extracts the flag with regex.
