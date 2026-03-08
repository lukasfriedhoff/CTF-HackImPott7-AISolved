# 01_LOGIC_Hello_Hardware
- Category: MSC (Low)
- Challenge ID: `chal-r1ktmxd33`

## What I did
- Flashed `hello_hardware.hex` to the board and observed output via UART/logic capture.
- For reproducibility, decoded UART data from a VCD trace (`udr0` register writes).
- Confirmed the challenge was solved and recorded extraction workflow.

## Why it works
- The firmware transmits the relevant bytes over the MCU UART path.
- Capturing `UDR0` writes gives exact transmitted bytes without manual oscilloscope decoding.

## Files
- `solve.py`: extracts UART bytes from a VCD trace and prints recovered text/flag candidates.
