#!/usr/bin/env python3
import argparse
import hashlib
import hmac
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "common"))
from ctf_client import CTFClient

CHAL_ID = "chal-9ppbiqs6i"
URL = "http://ctf.hackimpott.de:1345/"
HEX_RE = re.compile(r"([0-9a-f]{64})")


def get_sig(msg: str, klen: int) -> str:
    data = urllib.parse.urlencode({"message": msg, "key_len": str(klen)}).encode()
    req = urllib.request.Request(URL, data=data, method="POST")
    html = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", "ignore")
    m = HEX_RE.findall(html)
    if not m:
        raise RuntimeError("signature parse failed")
    return m[-1]


def recover_key(max_len: int = 32, msg: str = "recover") -> str:
    known = b""
    for k in range(1, max_len + 1):
        sig = get_sig(msg, k)
        found = None
        for b in range(256):
            cand = known + bytes([b])
            if hmac.new(cand, msg.encode(), hashlib.sha256).hexdigest() == sig:
                found = b
                break
        if found is None:
            break
        known += bytes([found])
    return known.decode("latin1")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--submit", action="store_true")
    p.add_argument("--team", default="GPT-5.3-Codex")
    p.add_argument("--secret", default="pommesbude")
    args = p.parse_args()

    flag = recover_key()
    print(flag)

    if args.submit:
        c = CTFClient(args.team, args.secret)
        print(c.submit(CHAL_ID, flag))


if __name__ == "__main__":
    main()
