#!/usr/bin/env python3
import argparse
import socket
import time

CHAL_ID = "chal-up8k8744q"
HOST = "10.40.149.184"
PORT = 1392


def check_candidate(host: str, port: int, candidate: str) -> tuple[bool, str]:
    s = socket.create_connection((host, port), timeout=5)
    s.settimeout(1.0)

    banner = b""
    try:
        banner = s.recv(4096)
    except Exception:
        pass

    s.sendall((candidate + "\n").encode())
    time.sleep(0.2)
    out = b""
    while True:
        try:
            out += s.recv(4096)
        except Exception:
            break

    s.close()
    text = (banner + out).decode("latin1", "ignore")
    return ("LED is ON" in text), text


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--host", default=HOST)
    p.add_argument("--port", type=int, default=PORT)
    p.add_argument("--candidate", default="")
    p.add_argument("--wordlist", default="")
    args = p.parse_args()

    if args.wordlist:
        for line in open(args.wordlist, "r", encoding="utf-8", errors="ignore"):
            cand = line.strip()
            if not cand:
                continue
            ok, _ = check_candidate(args.host, args.port, cand)
            print(f"{cand}: {'ON' if ok else 'OFF'}")
            if ok:
                print("FOUND:", cand)
                return
        return

    if not args.candidate:
        raise SystemExit("Provide --candidate or --wordlist")

    ok, text = check_candidate(args.host, args.port, args.candidate)
    print(text)
    print("result:", "ON" if ok else "OFF")


if __name__ == "__main__":
    main()
