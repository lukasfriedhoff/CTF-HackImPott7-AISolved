#!/usr/bin/env python3
import argparse
import re
from pathlib import Path

CHAL_ID = "chal-28btiuiwo"


def recover_from_log(text: str) -> str:
    # Pattern seen in capture: HdH.IdI.PdP.{d{...
    chars = "".join(m.group(1) for m in re.finditer(r"([A-Za-z{}])d\\1", text))
    m = re.search(r"HIP\{[A-Za-z0-9_!]+\}", chars)
    if m:
        return m.group(0)
    return chars


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--log", default="/tmp/frequencies.log")
    args = p.parse_args()

    raw = Path(args.log).read_text("latin1", "ignore")
    recovered = recover_from_log(raw)
    print(recovered)


if __name__ == "__main__":
    main()
