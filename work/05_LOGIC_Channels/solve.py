#!/usr/bin/env python3
import argparse
from pathlib import Path

CHAL_ID = "chal-vlx9q1gur"


def parse_symbols(lines: list[str]) -> dict[str, str]:
    syms: dict[str, str] = {}
    for ln in lines:
        if ln.startswith("$var"):
            parts = ln.split()
            if len(parts) >= 5:
                syms[parts[4]] = parts[3]
    return syms


def parse_samples(path: Path, clk_bit: int = 1) -> list[int]:
    lines = path.read_text("latin1").splitlines()
    syms = parse_symbols(lines)
    s_portb = syms.get("portb")
    s_portd = syms.get("portd")
    if not s_portb or not s_portd:
        raise RuntimeError("portb/portd not found")

    val_b = None
    val_d = None
    prev_clk = None
    samples: list[int] = []

    for ln in lines:
        if not ln.startswith("b"):
            continue
        bits, sym = ln[1:].split(" ", 1)
        if "x" in bits:
            continue
        sym = sym.strip()
        v = int(bits, 2)
        if sym == s_portd:
            val_d = v
        elif sym == s_portb:
            val_b = v
            clk = (val_b >> clk_bit) & 1
            if prev_clk is not None and prev_clk == 0 and clk == 1 and val_d is not None:
                samples.append(val_d)
            prev_clk = clk

    return samples


def bitstream_to_ascii(samples: list[int], data_bit: int) -> str:
    bits = [(x >> data_bit) & 1 for x in samples]
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        b = 0
        for j in range(8):
            b |= bits[i + j] << j
        out.append(b)
    return "".join(chr(c) if 32 <= c < 127 else "." for c in out)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--vcd", default="/tmp/channels.vcd")
    args = p.parse_args()

    samples = parse_samples(Path(args.vcd), clk_bit=1)
    print(f"samples={len(samples)}")
    for bit in range(8):
        txt = bitstream_to_ascii(samples, bit)
        score = sum(ch.isalnum() or ch in "{}_" for ch in txt[:80])
        if score > 8:
            print(f"bit{bit}: {txt[:120]}")


if __name__ == "__main__":
    main()
