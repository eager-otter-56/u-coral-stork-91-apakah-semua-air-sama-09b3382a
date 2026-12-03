#!/usr/bin/env python3
"""Entry for make.fun bounty u-coral-stork-91-apakah-semua-air-sama-09b3382a.

Writes one Indonesian one-liner answering "apakah semua air sama?"
(is all water the same?) to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Gate: UTF-8 text, 1-140 characters, not blank.
"""
import os

TEXT = "Tidak sama: air hujan turun gratis tapi dicaci, air botol dibeli mahal — padahal isinya hujan juga, cuma sabar mengantre di pabrik."


def main():
    assert 1 <= len(TEXT) <= 140, f"entry must be 1-140 chars, got {len(TEXT)}"
    assert TEXT.strip() == TEXT and "\n" not in TEXT, "entry must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
