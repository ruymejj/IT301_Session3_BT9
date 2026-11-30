
import statistics
import time
import timeit
from bao_cao_ca import make_big_orders, report_fast

orders = make_big_orders(50000)

perf_times = []

for i in range(20):
    start = time.perf_counter()
    report_fast(orders, 3)
    end = time.perf_counter()
    perf_times.append(end - start)

print("Đo perf_counter (20 lần):")
print(f"Nhỏ nhất: {min(perf_times) * 1000:.4f} ms")
print(f"Lớn nhất: {max(perf_times) * 1000:.4f} ms")
print(f"Trung vị: {statistics.median(perf_times) * 1000:.4f} ms")

repeat_times = timeit.repeat(
    lambda: report_fast(orders, 3),
    repeat=5,
    number=10
)

repeat_per_call = [t / 10 for t in repeat_times]

print("\nĐo timeit.repeat (5 lượt, mỗi lượt 10 lần):")
for i in range(len(repeat_times)):
    print(f"Lượt {i + 1}: {repeat_times[i] * 1000:.4f} ms cho 10 lần")

print(f"Nhỏ nhất mỗi lần: {min(repeat_per_call) * 1000:.4f} ms")
print(f"Lớn nhất mỗi lần: {max(repeat_per_call) * 1000:.4f} ms")
print(f"Trung vị mỗi lần: {statistics.median(repeat_per_call) * 1000:.4f} ms")
