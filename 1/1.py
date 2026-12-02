
from functools import reduce # Valid in Python 2.6+, required in Python 3
import operator
import time

start = time.time_ns() / 1_000_000
with open("1/input.txt") as f:
    lines = f.readlines()
counts = dict()
for line in lines:
    counts[line] = counts.get(line, 0) + 1
values = sorted(counts.items(), key = lambda x: x[1])
top_values = list(map(lambda x: int(x[0][:-1]), values[-3:]))
top_id = reduce(operator.mul, top_values, 1)
bottom_values = list(map(lambda x: int(x[0][:-1]), values[:3]))
bottom_id = reduce(operator.mul, bottom_values, 1)
end = time.time_ns() / 1_000_000
print(f"Top: {" * ".join(map(str, top_values))} = {top_id}")
print(f"Bottom: {" * ".join(map(str, bottom_values))} = {bottom_id}")
print(f"took {end-start} ms")