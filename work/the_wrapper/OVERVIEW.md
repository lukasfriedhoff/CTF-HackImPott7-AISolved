# the_wrapper
- Category: WEB (Medium)
- Challenge ID: `chal-b4qdtrmg3`

## What I did
- Reviewed `index.php` and found unsanitized `include($_GET['lang'])`.
- Used PHP wrapper: `php://filter/convert.base64-encode/resource=flag.php`.
- Decoded included source and extracted `$flag` value.

## Why it works
- Local file inclusion with stream wrappers bypasses direct rendering constraints.
- Base64 filter leaks source code instead of executing variable silently.

## Files
- `solve.py`: LFI wrapper exploit and decode.
