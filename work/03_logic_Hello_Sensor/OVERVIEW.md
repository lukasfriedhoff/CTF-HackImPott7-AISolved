# 03_logic_Hello_Sensor
- Category: MSC (Low)
- Challenge ID: `chal-03774ukrh`

## What I did
- Traced AVR TWI registers and extracted writes to `TWDR` from the VCD capture.
- Decoded transmitted bytes as ASCII over the I2C/TWI stream.
- Recovered flag text directly from bus payload:
  - `HIP{I2C_HURRA!}`

## Why it works
- The firmware sends plaintext payload through the TWI data register.
- Register-level trace avoids analog decoding and preserves exact byte values.

## Files
- `solve.py`: parses `twdr` writes from VCD and extracts the flag.
