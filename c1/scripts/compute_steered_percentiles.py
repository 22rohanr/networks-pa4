import numpy as np

with open("../results/steered/times_seconds.txt") as f:
    vals = np.array([float(x.strip()) for x in f if x.strip()])

for p in [50, 90, 95, 99]:
    print(f"P{p}: {np.percentile(vals, p):.4f} s")
