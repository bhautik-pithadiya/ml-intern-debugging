# type_d_performance/L2/run.py
from trainer import benchmark
result = benchmark(n_epochs=50)
print(f"Slow (CSV in loop): {result['slow_seconds']:.4f}s")
print(f"Fast (CSV once):    {result['fast_seconds']:.6f}s")
print(f"Speedup:            {result['speedup']:.1f}x")
