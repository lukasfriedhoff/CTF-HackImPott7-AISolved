# glitchify
- Category: PWN (Medium)
- Challenge ID: `chal-qjbi6s5gk`

## What I did
- Identified that the BMP processing backend can be crashed/abused by a crafted 24-bit BMP payload.
- Uploaded the crafted image payload (`glitch_exp.bmp`) to trigger unintended behavior in the native glitcher.
- Extracted returned flag from HTTP response body:
  - `{flag: X0R_Scr4mbl3d_Sh3llc0d3_F0r_Th3_Win}`

## Why it works
- The service warns about fragile native processing for image dimensions/content.
- Carefully crafted BMP metadata/data causes memory-unsafe behavior and exposes flag output in the server response.

## Files
- `solve.py`: posts crafted BMP as multipart form-data and extracts the flag.
- `glitch_exp.bmp`: exploit payload used for the solve.
