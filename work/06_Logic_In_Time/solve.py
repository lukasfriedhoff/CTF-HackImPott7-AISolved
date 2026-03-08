#!/usr/bin/env python3
import argparse
import statistics
from pathlib import Path

CHAL_ID = "chal-rca8sip70"


def parse_port_bit(path: Path, varname: str = "portb", bit: int = 5):
    lines = path.read_text("latin1").splitlines()
    sym = None
    for ln in lines:
        if ln.startswith("$var") and f" {varname} $end" in ln:
            sym = ln.split()[3]
            break
    if not sym:
        raise RuntimeError(f"Variable not found: {varname}")

    t = 0
    cur = None
    edges = []
    for ln in lines:
        if ln.startswith("#"):
            t = int(ln[1:])
            continue
        if ln.startswith("b") and ln.endswith(f" {sym}"):
            bits = ln[1:].split(" ", 1)[0]
            if "x" in bits:
                continue
            v = (int(bits, 2) >> bit) & 1
            if cur is None:
                cur = v
            elif v != cur:
                edges.append((t, v))
                cur = v
    return edges


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--vcd", default="/tmp/in_time.vcd")
    args = p.parse_args()

    edges = parse_port_bit(Path(args.vcd), "portb", 5)
    if len(edges) < 2:
        raise RuntimeError("Not enough edges")

    durations = [(state, t2 - t1) for (t1, state), (t2, _) in zip(edges, edges[1:])]
    highs = [d for state, d in durations if state == 1]
    unit = statistics.median(sorted(highs)[: max(1, len(highs) // 4)]) if highs else 1

    print(f"estimated_high_unit={unit:.1f} (10ns ticks)")
    print("first pulses (H/L, duration, rounded_units):")
    for state, d in durations[:120]:
        print(f"{'H' if state else 'L'} {d} {round(d / unit)}")


if __name__ == "__main__":
    main()
