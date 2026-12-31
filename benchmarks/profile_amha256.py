import cProfile
import pstats
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from amha256 import amha256

data = b"AMHA-256 profiling " * 1000

profiler = cProfile.Profile()
profiler.enable()

for _ in range(10):
    amha256(data)

profiler.disable()

stats = pstats.Stats(profiler)
stats.strip_dirs().sort_stats("cumulative").print_stats(15)
