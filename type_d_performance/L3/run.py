# type_d_performance/L3/run.py
import tracemalloc
from accumulator import process_batches_slow, process_batches_fast

print("=== Slow (memory accumulation) ===")
tracemalloc.start()
df_slow = process_batches_slow(n_batches=100, batch_size=500)
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"Shape: {df_slow.shape}, Peak memory: {peak / 1024 / 1024:.1f} MB")

print("\n=== Fast (dict accumulation) ===")
tracemalloc.start()
df_fast = process_batches_fast(n_batches=100, batch_size=500)
current2, peak2 = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"Shape: {df_fast.shape}, Peak memory: {peak2 / 1024 / 1024:.1f} MB")
print(f"\nMemory ratio slow/fast: {peak/peak2:.1f}x")
