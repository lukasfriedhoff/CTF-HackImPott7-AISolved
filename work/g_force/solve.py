#!/usr/bin/env python3
import argparse
import socket
import time

CHAL_ID = "chal-lvgf2lrdz"
HOST = "10.40.149.184"
PORT = 1378


def recv_some(sock: socket.socket, wait: float = 0.2) -> str:
    time.sleep(wait)
    out = b""
    while True:
        try:
            out += sock.recv(4096)
        except Exception:
            break
    return out.decode("latin1", "ignore")


def send_cmd(sock: socket.socket, cmd: str) -> str:
    sock.sendall((cmd + "\n").encode())
    return recv_some(sock)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--host", default=HOST)
    p.add_argument("--port", type=int, default=PORT)
    p.add_argument(
        "--script",
        nargs="*",
        default=["help", "info", "ram 0 128", "debug on", "execute", "info"],
    )
    args = p.parse_args()

    s = socket.create_connection((args.host, args.port), timeout=5)
    s.settimeout(0.5)

    banner = recv_some(s)
    print(banner, end="")

    for cmd in args.script:
        out = send_cmd(s, cmd)
        print(f"\n$ {cmd}\n{out}", end="")

    s.close()


if __name__ == "__main__":
    main()
