import tracemalloc
from pathlib import Path

from python_advanced.readers import high_salary, read_all, read_lines

path = Path("big.csv")

tracemalloc.start()
count = sum(1 for _ in high_salary(read_lines(path), 54000))
_, lazy_peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

tracemalloc.start()
rows = [r for r in read_all(path) if int(r.split(",")[2]) >= 54000]
_, eager_peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"lazy:  {count} rows, peak {lazy_peak / 1e6:.1f} MB")
print(f"eager: {len(rows)} rows, peak {eager_peak / 1e6:.1f} MB")