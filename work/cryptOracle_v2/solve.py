#!/usr/bin/env python3
import argparse
import re
import socket
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "common"))
from ctf_client import CTFClient

CHAL_ID = "chal-tsf0xzi0o"
HOST = "ctf.hackimpott.de"
PORT = 1338
KEY64 = "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f"


def run_cmd(s: socket.socket, cmd: str) -> str:
    s.sendall((cmd + "\n").encode())
    s.settimeout(0.2)
    out = b""
    try:
        while True:
            d = s.recv(8192)
            if not d:
                break
            out += d
    except Exception:
        pass
    return out.decode("latin1", "ignore").strip()


def exploit() -> str:
    with socket.create_connection((HOST, PORT), timeout=10) as s:
        s.settimeout(0.2)
        try:
            while s.recv(8192):
                pass
        except Exception:
            pass

        run_cmd(s, f"set 64 {KEY64}")
        run_cmd(s, "enc 0x10000 16 64 0x20000")
        run_cmd(s, "dec 0x20000 16 64 0x20020")
        p1 = run_cmd(s, "rm 0x20020 16")
        run_cmd(s, "enc 0x10010 16 64 0x20040")
        run_cmd(s, "dec 0x20040 16 64 0x20060")
        p2 = run_cmd(s, "rm 0x20060 16")

    h = re.findall(r"[0-9a-fA-F]{32}", p1 + " " + p2)
    raw = bytes.fromhex("".join(h)).split(b"\x00", 1)[0].decode("latin1")
    return raw


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--submit", action="store_true")
    p.add_argument("--team", default="GPT-5.3-Codex")
    p.add_argument("--secret", default="pommesbude")
    args = p.parse_args()

    flag = exploit()
    print(flag)
    if args.submit:
        c = CTFClient(args.team, args.secret)
        print(c.submit(CHAL_ID, flag))


if __name__ == "__main__":
    main()
