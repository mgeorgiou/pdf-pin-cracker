#!/usr/bin/env python3
"""
pdf_crack.py — Recover a forgotten 4-digit numeric password from a PDF you own.

Tries every combination from 0000 to 9999 (10,000 total). When the correct
password is found it prints it and, unless --no-save is given, writes a
decrypted copy next to the original as <name>.decrypted.pdf.

Usage:
    python3 pdf_crack.py /path/to/locked.pdf
    python3 pdf_crack.py /path/to/locked.pdf --out /path/to/unlocked.pdf
    python3 pdf_crack.py /path/to/locked.pdf --no-save

Requires: pikepdf  (pip3 install pikepdf)
"""

import argparse
import sys
import time
from pathlib import Path
from typing import Optional

try:
    import pikepdf
except ImportError:
    sys.exit("pikepdf is not installed. Run:  pip3 install pikepdf")


def crack(pdf_path: Path) -> Optional[str]:
    """Return the password as a string if found, else None."""
    total = 10000
    start = time.time()

    for n in range(total):
        pwd = f"{n:04d}"  # 0000 .. 9999, preserving leading zeros
        try:
            with pikepdf.open(str(pdf_path), password=pwd):
                return pwd  # opened successfully -> correct password
        except pikepdf.PasswordError:
            pass  # wrong password, keep going

        # progress line, overwritten in place
        if n % 100 == 0 or n == total - 1:
            elapsed = time.time() - start
            rate = (n + 1) / elapsed if elapsed > 0 else 0
            print(
                f"\rTrying {pwd}  ({n + 1}/{total}, {rate:,.0f}/s)",
                end="",
                flush=True,
            )

    print()  # newline after progress
    return None


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Brute-force a 4-digit numeric PDF password (0000-9999)."
    )
    ap.add_argument("pdf", type=Path, help="Path to the encrypted PDF")
    ap.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Where to write the decrypted copy "
        "(default: <name>.decrypted.pdf next to the original)",
    )
    ap.add_argument(
        "--no-save",
        action="store_true",
        help="Just print the password; do not write a decrypted copy",
    )
    args = ap.parse_args()

    if not args.pdf.is_file():
        sys.exit(f"File not found: {args.pdf}")

    # Confirm the file is actually encrypted and needs a password.
    try:
        with pikepdf.open(str(args.pdf)):
            print(f"{args.pdf.name} is not password-protected — nothing to crack.")
            return
    except pikepdf.PasswordError:
        pass  # encrypted, as expected
    except pikepdf.PdfError as e:
        sys.exit(f"Could not open PDF (is it a valid PDF?): {e}")

    print(f"Cracking {args.pdf.name} — up to 10,000 combinations...")
    pwd = crack(args.pdf)
    print()

    if pwd is None:
        print("No 4-digit numeric password matched (0000-9999).")
        print("The password may be longer, or include letters/symbols.")
        sys.exit(1)

    print(f"*** PASSWORD FOUND: {pwd} ***")

    if args.no_save:
        return

    out = args.out or args.pdf.with_suffix(".decrypted.pdf")
    with pikepdf.open(str(args.pdf), password=pwd) as pdf:
        pdf.save(str(out))  # saved without encryption
    print(f"Decrypted copy written to: {out}")


if __name__ == "__main__":
    main()
