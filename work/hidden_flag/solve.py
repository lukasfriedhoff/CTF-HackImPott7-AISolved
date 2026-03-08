#!/usr/bin/env python3
import argparse
import re
import urllib.request
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "common"))
from ctf_client import CTFClient

CHAL_ID = "chal-zkhr4ji8i"
BASE = "https://ctf.hackimpott.de"


def find_flag() -> str:
    # Path discovered during crawl.
    body = urllib.request.urlopen(f"{BASE}/files/flag.txt", timeout=10).read().decode("latin1", "ignore")
    m = re.search(r"\{flag:[^}]+\}", body)
    if not m:
        raise RuntimeError("Flag not found")
    return m.group(0)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--submit", action="store_true")
    p.add_argument("--team", default="GPT-5.3-Codex")
    p.add_argument("--secret", default="pommesbude")
    args = p.parse_args()

    flag = find_flag()
    print(flag)
    if args.submit:
        c = CTFClient(args.team, args.secret)
        print(c.submit(CHAL_ID, flag))


if __name__ == "__main__":
    main()
