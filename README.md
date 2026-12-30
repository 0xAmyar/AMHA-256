# AMHA-256

**An experimental 256-bit hash function written in pure Python.**

AMHA-256 is a small educational project for exploring message padding, block
processing, bitwise operations, mixing functions, and digest formatting.

> [!WARNING]
> **AMHA-256 is not cryptographically reviewed and must not be used for
> security.** Do not use it for password storage, digital signatures,
> authentication, or verifying important files. For real applications, use
> SHA-256, SHA-3, or BLAKE2 from a trusted cryptographic library.

## Features

- 256-bit digest (64 hexadecimal characters)
- UTF-8 support for Python strings
- Accepts `bytes`, `bytearray`, and `memoryview`
- Command-line interface
- No third-party dependencies

## Quick start

Requires Python 3.10 or newer.

```bash
git clone https://github.com/YOUR-USERNAME/AMHA-256.git
cd AMHA-256
python amha256.py --text "Hello, world!"
```

Hash a file:

```bash
python amha256.py --file ./example.txt
```

## Use it in Python

```python
from amha256 import amha256

digest = amha256("Hello, world!")
print(digest)
```

## Run tests

```bash
python -m unittest -v
```

## Design overview

1. Input strings are encoded as UTF-8.
2. A domain marker is prepended to distinguish AMHA-256 input from other uses.
3. The message is padded to 64-byte blocks and the original message bit length
   is appended as a 64-bit big-endian integer.
4. Each block is mixed into an eight-word (256-bit) internal state over 32
   rounds.
5. The final eight 32-bit words are returned as 64 hexadecimal characters.

The initialization values and round constants are reproducibly generated from
fixed seeds. This makes the implementation deterministic; it does **not** make
the construction secure.

## Project status

Experimental / educational. The design has not undergone independent
cryptanalysis, formal review, or security testing. A 256-bit output alone does
not imply 256-bit security.

## Benchmark Results

Test environment:
- Python 3.13
- Windows
- 100 iterations

| Algorithm | Execution Time |
|---|---:|
| AMHA-256 | 1.9377 s |
| SHA-256 | 0.0023 s |

Note: Results are environment-dependent.
AMHA-256 is experimental and not intended
for production security.

### Test Environment

- Operating System: Windows
- Python Version: 3.13
- Iterations: 100
- Input: "AMHA-256 Benchmark " repeated 1000 times
- Timer: time.perf_counter()

## Performance Comparison

Based on 5 benchmark runs:

| Metric | AMHA-256 | SHA-256 |
|---|---:|---:|
| Median | 1.9668s | 0.0015s |
| Minimum | 1.9530s | 0.0011s |
| Maximum | 2.0747s | 0.0018s |

SHA-256 is significantly faster in this test.

These results measure implementation speed,
not cryptographic security.

### Memory Usage

Peak Python-tracked memory measured with tracemalloc:

| Algorithm | Peak Memory |
|---|---:|
| AMHA-256 | 122.06 KB |
| SHA-256 | 25.52 KB |

AMHA-256 used approximately 4.8x more
Python-tracked memory in this test.

## License

MIT. See [LICENSE](LICENSE).
