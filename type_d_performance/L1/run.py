# type_d_performance/L1/run.py
from label_encoder import benchmark
result = benchmark(n=5000)
print(f"Slow (O(n²)): {result['slow_seconds']:.4f}s")
print(f"Fast (O(n)):  {result['fast_seconds']:.6f}s")
print(f"Speedup:      {result['speedup']:.1f}x")
