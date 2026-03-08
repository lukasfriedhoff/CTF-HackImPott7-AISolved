# tragic_magic
- Category: MSC (Low)
- Challenge ID: `chal-uyxl6omy7`

## What I did
- Inspected file header and found PNG signature corrupted (`UPNGAA...`).
- Repaired first 8 bytes to valid PNG magic.
- OCR'd corrected image and extracted flag text.

## Why it works
- File corruption was only at the signature level; image payload remained valid.
- Once the decoder accepted the image, the visible flag text became recoverable.

## Files
- `solve.py`: repairs header and OCRs image.
