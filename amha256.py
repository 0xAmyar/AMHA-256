"""AMHA-256: an experimental, educational 256-bit hash.

WARNING: This is a home-grown construction for learning and experimentation.
Do not use it for passwords, signatures, authentication, integrity guarantees,
or any security-sensitive purpose. Use SHA-256, SHA-3, or BLAKE2 instead.
"""
from __future__ import annotations

import argparse
from pathlib import Path

_MASK = 0xFFFFFFFF
_BLOCK_SIZE = 64
_DOMAIN = b"AMHA-256\x01"

def _rotr(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & _MASK

def _rotl(x: int, n: int) -> int:
    return ((x << n) | (x >> (32 - n))) & _MASK

def _splitmix32(seed: int) -> int:
    """Small deterministic mixer used only to define this demo's constants."""
    z = (seed + 0x9E3779B9) & _MASK
    z = ((z ^ (z >> 16)) * 0x85EBCA6B) & _MASK
    z = ((z ^ (z >> 13)) * 0xC2B2AE35) & _MASK
    return (z ^ (z >> 16)) & _MASK

# Fixed, reproducible parameters. These are not claimed to be cryptographically
# derived or independently analyzed.
_IV = tuple(_splitmix32(0xA4A4 + i * 0x101) for i in range(8))
_K = tuple(_splitmix32(0x2560 + i * 0x9E37) for i in range(32))
_SCHEDULE_C = tuple(_splitmix32(0x5CED + i * 0x45D9) for i in range(16))

def _compress(state: tuple[int, ...], block: bytes) -> tuple[int, ...]:
    words = [
        int.from_bytes(block[i:i + 4], "big")
        for i in range(0, _BLOCK_SIZE, 4)
    ]
    for i in range(16, 32):
        x = words[i - 3]
        y = words[i - 8]
        z = words[i - 13]
        new_word = (
            _rotr(x, 7) ^ _rotl(y, 9) ^ (z >> 3)
            ^ words[i - 16] ^ _SCHEDULE_C[i - 16]
        ) & _MASK
        words.append(new_word)

    a, b, c, d, e, f, g, h = state
    for i in range(32):
        choose = (e & f) ^ ((~e) & g)
        majority = (a & b) ^ (a & c) ^ (b & c)
        sigma_e = _rotr(e, 6) ^ _rotl(e, 5) ^ _rotr(e, 11)
        sigma_a = _rotl(a, 2) ^ _rotr(a, 7) ^ _rotr(a, 13)

        t1 = (h + sigma_e + choose + _K[i] + words[i]) & _MASK
        t2 = (sigma_a + majority) & _MASK

        a, b, c, d, e, f, g, h = (
            (t1 + t2) & _MASK, a, b, c,
            (d + t1) & _MASK, e, f, g
        )

    result = (a, b, c, d, e, f, g, h)
    return tuple((old + new) & _MASK for old, new in zip(state, result))

def amha256(data: bytes | bytearray | memoryview | str) -> str:
    """Return the AMHA-256 digest as 64 lowercase hexadecimal characters.

    Strings are encoded as UTF-8. Byte-like inputs are hashed as-is.
    """
    if isinstance(data, str):
        raw = data.encode("utf-8")
    elif isinstance(data, (bytes, bytearray, memoryview)):
        raw = bytes(data)
    else:
        raise TypeError("data must be str or a bytes-like object")

    bit_length = len(raw) * 8
    if bit_length >= (1 << 64):
        raise ValueError("input is too large for the 64-bit length field")

    message = _DOMAIN + raw
    # Encode the original message length, not the domain separator length.
    padded = message + b"\x80"
    padded += b"\x00" * ((56 - (len(padded) % 64)) % 64)
    padded += bit_length.to_bytes(8, "big")

    state = _IV
    for offset in range(0, len(padded), _BLOCK_SIZE):
        state = _compress(state, padded[offset:offset + _BLOCK_SIZE])

    return "".join(f"{word:08x}" for word in state)

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate an experimental AMHA-256 digest."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-t", "--text", help="text to hash (UTF-8)")
    group.add_argument("-f", "--file", type=Path, help="file to hash")
    args = parser.parse_args()

    if args.file is not None:
        digest = amha256(args.file.read_bytes())
    else:
        digest = amha256(args.text)
    print(digest)

if __name__ == "__main__":
    main()
