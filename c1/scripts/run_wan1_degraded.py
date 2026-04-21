import requests
import time
import os

URL = "http://10.81.140.177:5000/order/grocery"
N = 15

payload = {
    "customer_id": "c1",
    "items": [{"name": "milk", "quantity": 1}]
}

headers = {"Content-Type": "application/json"}

out_dir = "../results/wan1_degraded"
os.makedirs(out_dir, exist_ok=True)

times = []

for i in range(N):
    start = time.time()
    r = requests.post(URL, json=payload, headers=headers, timeout=90)
    end = time.time()
    latency = end - start
    times.append(latency)
    print(f"Request {i}: status={r.status_code} latency={latency:.4f}s")

with open(f"{out_dir}/times_seconds.txt", "w") as f:
    for t in times:
        f.write(f"{t}\n")
