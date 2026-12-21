"""
QR Code Generator - turn any text or link into a QR PNG.

Requires: pip install "qrcode[pil]"

Usage:
    python qr_generator.py "https://github.com/Utshab15"
    python qr_generator.py "https://github.com/Utshab15" my_qr.png
"""

import sys

import qrcode


def make(data: str, out: str = "qr.png") -> str:
    img = qrcode.make(data)
    img.save(out)
    return out


if __name__ == "__main__":
    data = sys.argv[1] if len(sys.argv) > 1 else "https://github.com/Utshab15"
    out = sys.argv[2] if len(sys.argv) > 2 else "qr.png"
    print(f"Saved {make(data, out)}")
