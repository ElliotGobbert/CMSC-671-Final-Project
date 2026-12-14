---
page_id: "2712731655"
title: "Scheduling Recurring Jobs with Scrontab"
breadcrumb: "UMBC HPCF - chip > Slurm > Scheduling Recurring Jobs with Scrontab"
updated_at: "2026-10-30T15:05:01.340Z"
version: 4
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/2712731655/Scheduling+Recurring+Jobs+with+Scrontab"
---

# Scheduling Recurring Jobs with Scrontab

`scrontab` (Slurm Crontab) allows you to schedule periodic, recurring jobs on the cluster using familiar `cron` timing syntax while respecting Slurm resource management and allocation rules.

Before using `scrontab`, review the basic cluster usage guidelines:

- <https://umbc.atlassian.net/wiki/x/GwChTw>
- [chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage)
- [chip-cpu QOS Restrictions](https://umbc.atlassian.net/wiki/spaces/faq/pages/1173389327/chip-cpu+QOS+Restrictions)
- [chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage#Preemption) , [chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage#Preemption.1)

## Scrontab Example

This example demonstrates how to set up a recurring CPU benchmark that runs every 5 minutes and safely logs execution outputs.

### 1. Setting up the `scrontab` Entry

Run `scrontab-cpu -e` and insert the following:

```java
#SCRON --job-name=cpu_dgemm_bench
#SCRON --account=<your_pi_group>
#SCRON --partition=general
#SCRON --time=00:10:00
#SCRON --mem=16G
#SCRON --output=/path/to/your/storage/benchmarking/logs/scrontab_master_%j.out
#SCRON --error=/path/to/your/storage/benchmarking/logs/scrontab_master_%j.err

*/5 * * * * /bin/bash /path/to/your/storage/benchmarking/run_scrontab_cpu.sh
```

### 2. The Bash Wrapper Script (`run_scrontab_cpu.sh`)

This wrapper script sets up the execution environment and creates a timestamped output folder to prevent log overwrites.

```bash
#!/bin/bash
BENCH_DIR="/path/to/your/storage/benchmarking"
LOG_DIR="$BENCH_DIR/logs"

mkdir -p "$LOG_DIR"
cd "$BENCH_DIR" || exit 1

# Configure multi-threading environment
export OMP_NUM_THREADS=${SLURM_CPUS_ON_NODE:-$(nproc)}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS

# Activate virtual environment
source "$BENCH_DIR/venv/bin/activate"

# Generate a unique timestamped log file for this run
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
python "$BENCH_DIR/cpu_bench.py" > "$LOG_DIR/run_$TIMESTAMP.log" 2>&1
```

### 3. The Python Workload Script (`cpu_bench.py`)

This Python script executes a matrix multiplication (DGEMM) benchmark and exports JSON metrics.

```py
import time
import os
import platform
import json
import numpy as np

def run_dgemm_benchmark(matrix_size=8000, iterations=5):
    node_name = platform.node()
    cpu_count = os.cpu_count()

    print("==================================================")
    print(" HPC CPU DGEMM BENCHMARK")
    print(f" Node: {node_name}")
    print(f" Available CPU Cores: {cpu_count}")
    print(f" Matrix Dimensions: {matrix_size} x {matrix_size}")
    print("==================================================\n")

    # Operations for double-precision N x N matrix multiplication = 2 * N^3
    flops_per_iter = 2.0 * (matrix_size ** 3)

    print("Allocating matrices in memory...")
    A = np.random.randn(matrix_size, matrix_size).astype(np.float64)
    B = np.random.randn(matrix_size, matrix_size).astype(np.float64)

    # Warm-up run
    print("Warming up CPU cores...")
    _ = np.dot(A[:1000, :1000], B[:1000, :1000])

    print(f"Executing {iterations} benchmark passes...")
    gflops_list = []
    times = []

    for i in range(iterations):
        start_time = time.perf_counter()
        _ = np.dot(A, B)
        end_time = time.perf_counter()

        elapsed = end_time - start_time
        gflops = (flops_per_iter / elapsed) / 1e9

        times.append(elapsed)
        gflops_list.append(gflops)
        print(f"  Pass {i+1}: {elapsed:.4f} sec | {gflops:.2f} GFLOPS")

    avg_gflops = sum(gflops_list) / len(gflops_list)
    peak_gflops = max(gflops_list)

    results = {
        "node": node_name,
        "cores": cpu_count,
        "matrix_size": matrix_size,
        "avg_gflops": round(avg_gflops, 2),
        "peak_gflops": round(peak_gflops, 2),
        "min_time_sec": round(min(times), 4)
    }

    print("\n--------------------------------------------------")
    print(f" RESULT SUMMARY FOR {node_name}")
    print(f" Average Compute Throughput: {avg_gflops:.2f} GFLOPS")
    print(f" Peak Compute Throughput:    {peak_gflops:.2f} GFLOPS")
    print("--------------------------------------------------\n")

    # Save metrics JSON locally with timestamp identifier
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    out_file = f"cpu_{node_name}_{timestamp}.json"
    with open(out_file, "w") as f:
        json.dump(results, f, indent=2)
    print(f"Saved JSON metrics to {out_file}")

if __name__ == "__main__":
    run_dgemm_benchmark()
```

## Important Cluster Quirks & Core Concepts

### 1. Specifying the Cluster (CPU vs. GPU)

The cluster environment is split into distinct CPU and GPU Slurm configurations. Standard `scrontab` does not natively select between clusters within a single command. To route your job to the correct cluster, use the pre-configured system aliases:

|  |  |  |
| --- | --- | --- |
| **Target Cluster** | **Command Alias** | **Underlying Command** |
| **CPU Cluster** | `scrontab-cpu` | `SLURM_CONF=/cm/shared/apps/slurm/var/etc/chip-cpu/slurm.conf scrontab` |
| **GPU Cluster** | `scrontab-gpu` | `SLURM_CONF=/cm/shared/apps/slurm/var/etc/chip-gpu/slurm.conf scrontab` |

> **Note:** Run `alias` in your terminal at any time to verify these definitions. Always use `scrontab-cpu -e` or `scrontab-gpu -e` depending on where your job should run.

### 2. Output File Overwriting Pitfall (`%j` Behavior)

In standard Slurm batch scripts, `%j` inserts the unique Job ID into log filenames (e.g., `--output=job_%j.out`).

**In** `scrontab`**, this behaves differently:**

- A `scrontab` entry is created as **one persistent Slurm job** that triggers repeatedly on a timer.
- Because the Job ID remains constant across executions, using `--output=output_%j.out` will cause Slurm to **overwrite the exact same log file on every scheduled run**.

#### Recommended Solution:

Do not rely solely on `%j` for log differentiation. Instead:

1. Append timestamps inside your wrapper execution script.
2. Direct script outputs to date-stamped log files manually inside your script.

### 3. Understanding Job Queue States (`squeue` / `PD` State)

When an `scrontab` job is active:

- It remains present in `squeue` even when it is not actively computing.
- Between scheduled runs, it displays a **Pending (**`PD`**)** state with the reason `Slurm Cron`.
- **This is expected behavior.** The job is sitting in the queue waiting for its next cron trigger. Do not cancel the pending job unless you intend to disable the recurring schedule.

## `scrontab` Command Syntax

### Managing Your Schedules

```java
# Edit the crontab for the CPU cluster
scrontab-cpu -e

# View active recurring jobs on the CPU cluster
scrontab-cpu -l

# Remove all scrontab entries on the CPU cluster
scrontab-cpu -r

# Manage GPU cluster jobs similarly
scrontab-gpu -e
```

### Schedule Time Format

A `scrontab` schedule entry uses standard 5-field `cron` expressions:

```java
*  *  *  *  *  /path/to/command
│  │  │  │  │
│  │  │  │  └── Day of week (0 - 6) (0 is Sunday)
│  │  │  │───── Month (1 - 12)
│  │  │──────── Day of month (1 - 31)
│  │  └───────── Hour (0 - 23)
│  └──────────── Minute (0 - 59)
*  *  *  *  *
```

#### Common Examples:

- `*/5 * * * *` — Run every 5 minutes
- `0 * * * *` — Run at the start of every hour
- `0 0 * * *` — Run daily at midnight
- `0 8 * * 1` — Run every Monday at 8:00 AM

### `#SCRON` Directives

Inside your `scrontab` editor, specify resource allocations above the cron line using `#SCRON` directives (identical in syntax to `#SBATCH` parameters):

```java
#SCRON --job-name=my_recurring_job
#SCRON --account=<your_pi_group>
#SCRON --partition=general
#SCRON --time=00:15:00
#SCRON --cpus-per-task=4
#SCRON --mem=16G

# Schedule trigger line
0 */2 * * * /bin/bash /path/to/your/storage/run_job.sh
```

## Best Practices

1. **Always use cluster aliases:** Edit via `scrontab-cpu` or `scrontab-gpu` to ensure jobs go to the correct Slurm controller.
2. **Handle dynamic log naming:** Do not rely on `%j` alone for output logging; write outputs to timestamped filenames inside your script.
3. **Monitor persistent jobs:** Use `squeue -u <username>` to verify your recurring job status. Expect to see `PD` (Pending) between execution triggers.
4. **Clean up finished tasks:** Run `scrontab-cpu -r` or `scrontab-gpu -r` when recurring tasks are no longer needed to free cluster queue handles.
5. **Jobs run on Slurm time zone:** All scrontab entries will natively run on our clusters time zone - EST.
