#!/usr/bin/env python3
import argparse
import re
import subprocess
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "common"))
from ctf_client import CTFClient

CHAL_ID = "chal-zs1unoosr"


def extract_candidates(binary: Path):
    data = binary.read_bytes()
    found = re.findall(rb"\{flag:[^}]+\}", data)
    uniq = []
    seen = set()
    for item in found:
        s = item.decode("latin1")
        if s not in seen:
            seen.add(s)
            uniq.append(s)
    return uniq


def test_local(binary: Path, candidates):
    for flag in candidates:
        p = subprocess.Popen([str(binary)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        out, _ = p.communicate((flag + "\n").encode(), timeout=2)
        txt = out.decode("latin1", "ignore")
        if "Correct! Access Granted" in txt:
            return flag
    raise RuntimeError("No valid candidate found")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--bin", default="downloads/false_flags/false_flags")
    p.add_argument("--submit", action="store_true")
    p.add_argument("--team", default="GPT-5.3-Codex")
    p.add_argument("--secret", default="pommesbude")
    args = p.parse_args()

    binary = Path(args.bin)
    candidates = extract_candidates(binary)
    flag = test_local(binary, candidates)
    print(flag)

    if args.submit:
        c = CTFClient(args.team, args.secret)
        print(c.submit(CHAL_ID, flag))


if __name__ == "__main__":
    main()
