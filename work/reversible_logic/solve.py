#!/usr/bin/env python3
import argparse
import re
import socket
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "common"))
from ctf_client import CTFClient

HOST = "ctf.hackimpott.de"
PORT = 1315
CHAL_ID = "chal-my388sle6"


def recover_flag() -> str:
    msg = b"A" * 120
    with socket.create_connection((HOST, PORT), timeout=10) as s:
        _ = s.recv(4096)
        s.sendall(msg + b"\n")
        out = s.recv(8192).decode("latin1", "ignore")
    m = re.search(r"Encrypted Result \(Hex\): ([0-9a-fA-F]+)", out)
    if not m:
        raise RuntimeError("Could not parse ciphertext")
    ct = bytes.fromhex(m.group(1))
    pt = bytes([b ^ 0x41 for b in ct])
    return pt.decode()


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
