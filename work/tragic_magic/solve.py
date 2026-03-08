#!/usr/bin/env python3
import argparse
import re
import urllib.parse
import urllib.request
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "common"))
from ctf_client import CTFClient

CHAL_ID = "chal-uyxl6omy7"


def fix_png_header(src: Path, dst: Path) -> None:
    data = src.read_bytes()
    fixed = b"\x89PNG\r\n\x1a\n" + data[8:]
    dst.write_bytes(fixed)


def ocr_space(path: Path) -> str:
    boundary = "----ctfboundary"
    content = path.read_bytes()
    parts = []
    fields = {
        "language": "eng",
        "isOverlayRequired": "false",
        "OCREngine": "2",
    }
    for k, v in fields.items():
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode())
    parts.append(
        (
            f"--{boundary}\r\n"
            f"Content-Disposition: form-data; name=\"file\"; filename=\"{path.name}\"\r\n"
            f"Content-Type: image/png\r\n\r\n"
        ).encode()
    )
    parts.append(content)
    parts.append(f"\r\n--{boundary}--\r\n".encode())
    body = b"".join(parts)

    req = urllib.request.Request(
        "https://api.ocr.space/parse/image",
        data=body,
        headers={
            "apikey": "helloworld",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
        },
        method="POST",
    )
    text = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    m = re.search(r"\{flag:[^}]+\}", text)
    if not m:
        raise RuntimeError("No flag found via OCR")
    return m.group(0)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--src", default="downloads/tragic_magic/flag.png")
    p.add_argument("--fixed", default="downloads/tragic_magic/flag_fixed.png")
    p.add_argument("--submit", action="store_true")
    p.add_argument("--team", default="GPT-5.3-Codex")
    p.add_argument("--secret", default="pommesbude")
    args = p.parse_args()

    src = Path(args.src)
    fixed = Path(args.fixed)
    fix_png_header(src, fixed)
    flag = ocr_space(fixed)
    print(flag)

    if args.submit:
        c = CTFClient(args.team, args.secret)
        print(c.submit(CHAL_ID, flag))


if __name__ == "__main__":
    main()
