# selective_security
- Category: WEB (Low)
- Challenge ID: `chal-s0ydakdji`

## What I did
- Reviewed `main.go` and found string-formatted SQL query for admin password.
- Sent SQL injection payload in password: `' OR 1=1 -- -`.
- Received admin page with embedded flag.

## Why it works
- Query concatenates unsanitized password directly into SQL.
- Injection bypasses admin credential check.

## Files
- `solve.py`: sends injected login and extracts flag.
