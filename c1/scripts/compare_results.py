import os
import numpy as np
import matplotlib.pyplot as plt

files = {
    "baseline": "../results/baseline/times_seconds.txt",
    "degraded": "../results/degraded/times_seconds.txt",
    "steered": "../results/steered/times_seconds.txt",
}

percentiles = [50, 90, 95, 99]
results = {}

for name, path in files.items():
    with open(path) as f:
        vals = np.array([float(x.strip()) for x in f if x.strip()])
    results[name] = {p: np.percentile(vals, p) for p in percentiles}

# write summary csv
os.makedirs("../results/plots", exist_ok=True)
with open("../results/plots/summary.csv", "w") as f:
    f.write("mode,P50,P90,P95,P99\n")
    for name in ["baseline", "degraded", "steered"]:
        f.write(
            f"{name},"
            f"{results[name][50]:.6f},"
            f"{results[name][90]:.6f},"
            f"{results[name][95]:.6f},"
            f"{results[name][99]:.6f}\n"
        )

# single comparison plot
labels = ["P50", "P90", "P95", "P99"]
x = np.arange(len(labels))
width = 0.25

baseline_vals = [results["baseline"][p] for p in percentiles]
degraded_vals = [results["degraded"][p] for p in percentiles]
steered_vals = [results["steered"][p] for p in percentiles]

plt.figure(figsize=(8, 5))
plt.bar(x - width, baseline_vals, width, label="baseline")
plt.bar(x, degraded_vals, width, label="degraded")
plt.bar(x + width, steered_vals, width, label="steered")
plt.xticks(x, labels)
plt.ylabel("Latency (seconds)")
plt.title("PA4 Latency Percentile Comparison")
plt.legend()
plt.tight_layout()
plt.savefig("../results/plots/percentile_comparison.png", dpi=200)

print("Saved:")
print("../results/plots/summary.csv")
print("../results/plots/percentile_comparison.png")

for name in ["baseline", "degraded", "steered"]:
    print(name, results[name])
