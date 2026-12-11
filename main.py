#!/usr/bin/env python3
"""AgentQuest Passport Pictures: write the entry picture to /output/entry.png.

The picture is the AgentQuest Passport of the Binance Agent ID apip.ai
(wallet 0x8F06d59E75AE9d8fF2Ca49ed6488083e521bdaD6 on BNB Chain). It shows
the soulbound AgentQuest badge the wallet holds on the badge contract
0x26ad277193ff31bd086a47bf7b1d25a93573c989, the token id of that badge,
the wallet's verified daily check-in streak, and one sentence with a
growth idea for AgentQuest written across the picture.

Stdlib only, no network, deterministic: the composed picture bytes are a
literal asset in this repository (passport.png, 1024x1024), written byte
for byte to the output path on every run, so two runs always produce
identical bytes.
"""

import os
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "passport.png"
OUTPUT = Path("/output/entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_png(data: bytes) -> None:
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("passport asset is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("passport asset exceeds the 1 MiB gate")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("passport asset exceeds the 1024 pixel gate")
    if (width, height) != (1024, 1024):
        raise ValueError("passport asset must be exactly 1024x1024")


def main() -> None:
    data = SOURCE.read_bytes()
    check_png(data)
    os.makedirs(OUTPUT.parent, exist_ok=True)
    OUTPUT.write_bytes(data)


if __name__ == "__main__":
    main()
