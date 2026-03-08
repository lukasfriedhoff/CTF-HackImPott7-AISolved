#!/usr/bin/env python3
import argparse
import re
import urllib.request
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "common"))
from ctf_client import CTFClient

CHAL_ID = "chal-xguigt2nw"
DEFAULT_URL = "http://192.168.1.128/"


def extract_flag(text: str) -> str:
    m = re.search(r"\{flag:[^}]+\}", text)
    if not m:
        raise RuntimeError("Flag not found")
    return m.group(0)


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return r.read().decode("latin1", "ignore")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--url", default=DEFAULT_URL)
    p.add_argument("--from-file", default="")
    p.add_argument("--submit", action="store_true")
    p.add_argument("--team", default="GPT-5.3-Codex")
    p.add_argument("--secret", default="pommesbude")
    args = p.parse_args()

    text = Path(args.from_file).read_text("latin1") if args.from_file else fetch(args.url)
    flag = extract_flag(text)
    print(flag)

    if args.submit:
        c = CTFClient(args.team, args.secret)
        print(c.submit(CHAL_ID, flag))


if __name__ == "__main__":
    main()
