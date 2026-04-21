# Networks PA4
## Authors
Team 3 - Rohan Rashingkar, Franklin Hu, Jesse Zhong

**Note:** All scripts used to run experiments (baseline, degraded, steered, and percentile calculations) are located in the `c1/` folder.

---

## Overview
This project implements a distributed microservice system across four Kubernetes clusters (c1–c4) connected through WAN topologies on vm1 using ContainerLab. The goal was to evaluate namespace isolation, latency behavior, WAN degradation effects, and recovery through traffic steering.

---

## Setup
You can either:
- **Set up your own environment:**
  - Create a vm1 with ContainerLab
  - Create clusters c1–c4
  - Deploy services using the YAML files in this repo
- **Or use our setup (on Chameleon Cloud, team3-vm1 and the team3 folders in each M1 instance of C1-4):**

```bash
ssh vm1
ssh c1
ssh c2
ssh c3
ssh c4
```

All services are deployed under the `team3` namespace.

---

## Running Experiments

### 1. Namespace Enforcement

```bash
kubectl apply -f final-policy.yaml -n team3
```

Test from c1 (works):
```bash
kubectl exec -it -n team3 tmp-shell -- sh
curl -v http://:5000/order/grocery \
  -H "Content-Type: application/json" \
  -d '{"customer_id":"c1","items":[{"name":"milk","quantity":1}]}'
```

Test from another namespace (fails):
```bash
kubectl run test-client --image=curlimages/curl -n policy-test -- sleep 3600
kubectl exec -it -n policy-test test-client -- sh
curl http://:5000/order/grocery
```

---

### 2. Baseline Latency

```bash
cd ~/team3/pa4/scripts
source ~/team3/pa2_m2/.venv/bin/activate
python3 run_baseline.py
python3 compute_percentiles_generic.py ../results/baseline/times_seconds.txt
```

---

### 3. WAN Degradation (netem)

```bash
docker exec clab-pa3wan-r1 tc qdisc add dev eth2 root netem delay 100ms loss 10%
docker exec clab-pa3wan-r2 tc qdisc add dev eth1 root netem delay 100ms loss 10%
```

Then:
```bash
python3 run_degraded.py
python3 compute_percentiles_generic.py ../results/degraded/times_seconds.txt
```

---

### 4. Traffic Steering (Backup Path)

Update the target URL to:
```
http://<ordering-backup-wan-clusterip>:5000
```

Then run:
```bash
python3 run_steered.py
python3 compute_percentiles_generic.py ../results/steered/times_seconds.txt
```

---

## Summary
- Network policies restrict traffic correctly
- Baseline latency is fast and stable
- WAN degradation increases latency significantly
- Steering to backup path improves performance relative to degraded case

---

## Notes
- All experiments are run from c1
- Robots are deployed on c4
- WAN routing is handled on vm1 using ContainerLab and socat

---

## Repo Structure
```
vm1/      → WAN configs, netem, forwarding
c1/       → experiment scripts + results
c2/       → primary configs
c3/       → backup configs
c4/       → robot + inventory configs
writeup/  → report
results/  → plots
