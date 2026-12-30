import sys
import tracemalloc
from pathlib import Path
from hashlib import sha256

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from amha256 import amha256

DATA = "AMHA-256 Memory Benchmark " * 1000


def measure_memory(func):
    tracemalloc.start()
    func(DATA)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / 1024


amha_memory = measure_memory(amha256)
sha_memory = measure_memory(
    lambda data: sha256(data.encode()).hexdigest()
)

print(f"AMHA-256 peak memory: {amha_memory:.2f} KB")
print(f"SHA-256 peak memory: {sha_memory:.2f} KB")
