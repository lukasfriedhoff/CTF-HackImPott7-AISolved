#!/usr/bin/env python3
import argparse
import re
import socket
import time

CHAL_ID = "chal-fvvnprfrp"
HOST = "10.40.149.184"
PORT = 1365

# Recovered by reversing and inverting the 32-stage gear transform.
FLAG = "{flag: s1mpl3_m4th_but_h4rd_k3y}"


def validate_remote(host: str, port: int, candidate: str) -> str:
    s = socket.create_connection((host, port), timeout=5)
    s.settimeout(1.0)

    out = b""
    while True:
        try:
            chunk = s.recv(4096)
            if not chunk:
                break
            out += chunk
            if b"Enter string:" in out:
                break
        except Exception:
            break

    s.sendall((candidate + "\n").encode())
    time.sleep(0.2)
    while True:
        try:
            out += s.recv(4096)
        except Exception:
            break

    s.close()
    return out.decode("latin1", "ignore")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--validate", action="store_true")
    p.add_argument("--host", default=HOST)
    p.add_argument("--port", type=int, default=PORT)
    args = p.parse_args()

    print(FLAG)

    if args.validate:
        text = validate_remote(args.host, args.port, FLAG)
        print(text)
        m = re.search(r"\{flag:[^}]+\}", text)
        if m:
            print("remote_echoed:", m.group(0))


if __name__ == "__main__":
    main()
