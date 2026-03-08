#!/usr/bin/env python3
import argparse
import re
import socket
import subprocess
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "common"))
from ctf_client import CTFClient

CHAL_ID = "chal-hpe0piv9j"
LOCAL_BIN = Path("work/twisted/twisted/twisted")
REMOTE_HOST = "ctf.hackimpott.de"
REMOTE_PORT = 1350


def local_twist(s: str) -> bytes:
    out = subprocess.check_output([str(LOCAL_BIN), s]).decode("latin1", "ignore")
    hx = out.split(":")[-1].strip()
    return bytes.fromhex(hx)


def fetch_remote_twisted() -> bytes:
    with socket.create_connection((REMOTE_HOST, REMOTE_PORT), timeout=10) as s:
        data = s.recv(4096).decode("latin1", "ignore")
    m = re.search(r"([0-9a-fA-F]{64})", data)
    if not m:
        raise RuntimeError("remote twisted output not found")
    return bytes.fromhex(m.group(1))


def recover_flag() -> str:
    base = "A" * 32
    cbase = local_twist(base)

    # Input index -> output index permutation
    perm = [0] * 32
    for i in range(32):
        t = list(base)
        t[i] = "B"
        c = local_twist("".join(t))
        diff = [j for j, (a, b) in enumerate(zip(cbase, c)) if a != b]
        perm[i] = diff[0]

    # Per-position inverse map for printable bytes.
    printable = [chr(i) for i in range(32, 127)]
    inv = [dict() for _ in range(32)]
    for i in range(32):
        for ch in printable:
            t = list(base)
            t[i] = ch
            c = local_twist("".join(t))
            inv[i][c[perm[i]]] = ch

    remote = fetch_remote_twisted()
    out = []
    for i in range(32):
        out.append(inv[i][remote[perm[i]]])
    return "".join(out)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--submit", action="store_true")
    p.add_argument("--team", default="GPT-5.3-Codex")
    p.add_argument("--secret", default="pommesbude")
    args = p.parse_args()

    flag = recover_flag()
    print(flag)
    if args.submit:
        c = CTFClient(args.team, args.secret)
        print(c.submit(CHAL_ID, flag))


if __name__ == "__main__":
    main()
