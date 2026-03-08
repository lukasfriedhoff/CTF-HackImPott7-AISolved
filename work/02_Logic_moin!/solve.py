#!/usr/bin/env python3
import argparse
import statistics
from pathlib import Path

CHAL_ID = "chal-jcwafmbpg"


def parse_port_bit_toggles(path: Path, varname: str = "portb", bit: int = 3):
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
    p.add_argument("--vcd", default="/tmp/moin.vcd")
    args = p.parse_args()

    edges = parse_port_bit_toggles(Path(args.vcd), "portb", 3)
    if len(edges) < 2:
        raise RuntimeError("Not enough transitions")

    durations = [(state, t2 - t1) for (t1, state), (t2, _) in zip(edges, edges[1:])]
    small = [d for _, d in durations if d < 15000]
    unit = statistics.median(small) if small else 1

    print(f"estimated_unit={unit:.1f} (10ns ticks)")
    print("first transitions (state,duration,rounded_units):")
    for state, d in durations[:80]:
        print(f"{'H' if state else 'L'} {d} {round(d / unit)}")

    print("\nHint used during solve: HIP{.4..._0.._....} (lowercase)")
    print("The stream is lossy; this script is the pulse-analysis helper used to reconstruct candidates.")


if __name__ == "__main__":
    main()
