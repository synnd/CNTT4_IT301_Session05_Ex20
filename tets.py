
import time
import tracemalloc
from bao_cao_ca import summary_slow,summary_fast

def measure(func, trips, top):
    tracemalloc.start()

    start = time.perf_counter()
    func(trips, top)
    elapsed = time.perf_counter() - start

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return elapsed, peak / 1024


for n in [2000, 4000, 8000]:
    trips = [
        (f"BK{k}", "CANCELLED" if k % 7 == 0 else "DONE",
         20000 + k % 5 * 1000)
        for k in range(n)
    ]

    slow_time, slow_mem = measure(summary_slow, trips, 3)
    fast_time, fast_mem = measure(summary_fast, trips, 3)

    print(f"n = {n}")
    print(f"Slow: {slow_time:.6f}s, {slow_mem:.2f} KB")
    print(f"Fast: {fast_time:.6f}s, {fast_mem:.2f} KB")
