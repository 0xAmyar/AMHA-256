import time
import hashlib
import sys
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from amha256 import amha256

data = "AMHA-256 Benchmark " * 1000
iterations = 100
runs = 5

algorithms = {
    "AMHA-256": lambda: amha256(data),
    "SHA-256": lambda: hashlib.sha256(data.encode()).hexdigest()
}

for name, function in algorithms.items():
    results = []

    for _ in range(runs):
        start = time.perf_counter()

        for _ in range(iterations):
            function()

        results.append(time.perf_counter() - start)

    print(f"{name}:")
    print(f"  Median: {median(results):.4f} seconds")
    print(f"  Min: {min(results):.4f} seconds")
    print(f"  Max: {max(results):.4f} seconds")
