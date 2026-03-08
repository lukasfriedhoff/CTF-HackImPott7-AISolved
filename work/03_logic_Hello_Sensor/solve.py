#!/usr/bin/env python3
import argparse
import re
from pathlib import Path

CHAL_ID = "chal-03774ukrh"


def vcd_symbol(lines: list[str], varname: str) -> str:
    for ln in lines:
        if ln.startswith("$var") and f" {varname} $end" in ln:
            return ln.split()[3]
    raise RuntimeError(f"Variable not found in VCD: {varname}")


def extract_bytes(path: Path, varname: str = "twdr") -> bytes:
    lines = path.read_text("latin1").splitlines()
    sym = vcd_symbol(lines, varname)
    out = bytearray()
    for ln in lines:
        if ln.startswith("b") and ln.endswith(f" {sym}"):
            bits = ln[1:].split(" ", 1)[0]
            if "x" in bits:
                continue
            out.append(int(bits, 2) & 0xFF)
    return bytes(out)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--vcd", default="/tmp/hello_sensor_twi.vcd")
    args = p.parse_args()

    data = extract_bytes(Path(args.vcd), "twdr")
    text = data.decode("latin1", "ignore")
    print(text)

    m = re.search(r"HIP\{[^}]+\}|\{flag:[^}]+\}", text)
    if not m:
        raise RuntimeError("Flag pattern not found")
    print("FLAG:", m.group(0))


if __name__ == "__main__":
    main()
