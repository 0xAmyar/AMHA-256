import time
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from amha256 import amha256

data = "AMHA-256 Benchmark " * 1000

algorithms = {
    "AMHA-256": lambda: amha256(data),
    "SHA-256": lambda: hashlib.sha256(data.encode()).hexdigest()
}

for name, function in algorithms.items():
    start = time.perf_counter()

    for _ in range(100):
        function()

    elapsed = time.perf_counter() - start

    print(f"{name}: {elapsed:.4f} seconds")
