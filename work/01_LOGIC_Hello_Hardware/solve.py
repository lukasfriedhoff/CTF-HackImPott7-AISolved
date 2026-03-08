#!/usr/bin/env python3
import argparse
import re
from pathlib import Path

CHAL_ID = "chal-r1ktmxd33"


def vcd_symbol(lines: list[str], varname: str) -> str:
    for ln in lines:
        if ln.startswith("$var") and f" {varname} $end" in ln:
            return ln.split()[3]
    raise RuntimeError(f"Variable not found in VCD: {varname}")


def read_vcd_values(path: Path, varname: str) -> list[int]:
    lines = path.read_text("latin1").splitlines()
    sym = vcd_symbol(lines, varname)
    values: list[int] = []
    for ln in lines:
        if ln.startswith("b") and ln.endswith(f" {sym}"):
            bits = ln[1:].split(" ", 1)[0]
            if "x" in bits:
                continue
            values.append(int(bits, 2))
    return values


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--vcd", default="/tmp/hello_hardware_udr.vcd")
    args = p.parse_args()

    vals = read_vcd_values(Path(args.vcd), "udr0")
    if not vals:
        raise RuntimeError("No UART bytes found in trace")

    data = bytes(v & 0xFF for v in vals)
    text = data.decode("latin1", "ignore")
    print(text)

    m = re.search(r"HIP\{[^}]+\}|\{flag:[^}]+\}", text)
    if m:
        print("FLAG:", m.group(0))


if __name__ == "__main__":
    main()
