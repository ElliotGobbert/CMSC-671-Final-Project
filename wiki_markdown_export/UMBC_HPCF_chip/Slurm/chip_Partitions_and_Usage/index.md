---
page_id: "1249509377"
title: "chip Partitions and Usage"
breadcrumb: "UMBC HPCF - chip > Slurm > chip Partitions and Usage"
updated_at: "2026-10-30T15:55:46.102Z"
version: 67
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage"
---

# chip Partitions and Usage

**Contents of this Page**

- [chip-cpu Cluster](#chipPartitionsandUsage-chip-cpuCluster)
  - [Usage Requirements](#chipPartitionsandUsage-UsageRequirements)
  - [Partition Types](#chipPartitionsandUsage-PartitionTypes)
  - [Usage Examples](#chipPartitionsandUsage-UsageExamples)
- [chip-gpu Cluster](#chipPartitionsandUsage-chip-gpuCluster)
  - [Usage Requirements](#chipPartitionsandUsage-UsageRequirements.1)
  - [Partition Types](#chipPartitionsandUsage-PartitionTypes.1)
  - [Usage Examples](#chipPartitionsandUsage-UsageExamples.1)

---

The chip cluster consists of two main clusters: **chip-cpu** and **chip-gpu**, each with specific partitions and usage requirements. Each cluster is segmented into several partitions, each serving different access needs and user privileges. The partitions ensure equitable distribution and specialized access based on contribution and general availability.

# chip-cpu Cluster

![Untitled-20250811-202653.png](https://umbc.atlassian.net/wiki/download/attachments/1249509377/Untitled-20250811-202653.png?api=v2)

## Usage Requirements

All jobs on **chip-cpu** must specify the following for Slurm allocations

- **Cluster**: The Slurm cluster to request allocations from (chip-cpu) (`--cluster=chip-cpu`)
- **Account**: Your research group (`--account`)
- **Time**: Estimated job duration in minutes (`--time`)
- **Memory**: Estimated memory usage in MB (`--mem`)

## Partition Types

#### 1. **General Partition** (`general`)

- Open to all users
- No preemption risk
- Includes former taki hardware (`cpu2021` and `high_mem` nodes)

#### 2. **Faculty-Specific Partitions** (`pi_<umbcAccountName>`)

- Reserved for specific faculty and their students
- Highest priority for partition owners
- Named pattern: `pi_umbcAccountName`

#### 3. **Match Partition** (`match`)

- Contributors only
- No preemption between PI groups
- Resource limits prevent monopolization

#### 4. **Contributor Partition** (`contrib`)

- Contributors only
- Includes all contributor and DoIT nodes
- Jobs may be preempted by partition owners with “grace” period of 600s (=10min)
- Resource limits prevent monopolization-chip CPUs,

#### 5. Develop Partition (`develop`)

- Open to all users
- Intended for code development, testing, debugging, and short interactive jobs
- Maximum job time: **90 minutes**
- Maximum resources per job:

  - **4 CPU cores**
  - **50 GB memory**
- Includes nodes:

  - `c18-49`
  - `c18-50`

##### How to use the develop partition?

- `srun` only, the develop partition is intended for interactive jobs
- Example:

```java
# request job on develop partition with 5G of RAM, 1 CPU core, and 1 hour time limit 
srun --cluster=chip-cpu --partition=develop --qos=develop --mem=5G --time=1:00:00 --pty $SHELL

# request job on develop partition with maximum resources (50G of RAM, 4 CPU cores, 1.5 hour limit)
srun --cluster=chip-cpu --partition=develop --qos=develop --mem=50G --cpus-per-task=4 --time=1:30:00 --pty $SHELL
```

Jobs exceeding these limits must use another appropriate partition

## Usage Examples

### Everyone can run

```java
# On general partition
srun --cluster=chip-cpu --partition=general --account=pi_Z --qos=short --time=${time} --mem=${memory} --pty $SHELL

# On 2021 partition
srun --cluster=chip-cpu --partition=2021 --account=pi_Z --qos=short --time=${time} --mem=${memory} --pty $SHELL

# On 2018 partition
srun --cluster=chip-cpu --partition=2018 --account=pi_Z --qos=short --time=${time} --mem=${memory} --pty $SHELL
```

### Contributors can run

```java
# On their contributed nodes
srun --cluster=chip-cpu --partition=piA --account=pi_A --qos=pi_A --time=${time} --mem=${memory} --pty $SHELL

# Across entire 2024 partition (preemption risk)
srun --cluster=chip-cpu --partition=2024 --account=pi_A --qos=shared --time=${time} --mem=${memory} --pty $SHELL

# On match partition
srun --cluster=chip-cpu --partition=match --account=pi_A --qos=shared --time=${time} --mem=${memory} --pty $SHELL
```

---

# chip-gpu Cluster

![](https://umbc.atlassian.net/wiki/download/attachments/1249509377/%7B143D3952-818A-4A7B-8A8C-076C12434B0B%7D-20251018-114854.png?api=v2)

## Usage Requirements

All jobs on the **chip-gpu** cluster must specify:

- **Cluster**: The Slurm cluster to request allocations from (chip-gpu) (`--cluster=chip-gpu`)
- **Time**: Estimated job duration in minutes (`--time`)
- **GRES**: Generic Resources (GPUs) to be allocated (`--gres=gpu:$numberOfGPUs`)
- **Memory**: Estimated memory usage in MB (`--mem`)

Further, for those users attempting to charge PI-specific partitions, the following are also required:

- **Account**: Your research group (`--account`)
- **Partition**: Your research group (`--partition`)

## Partition Types

#### Default Partition (`gpu`)

- Open to all users
- If no partition is specified with `--partition`, this is the partition the allocation is charged to
- Includes all nodes
- Jobs can be preempted after 3 days
- Preemption “grace” period of 600 seconds (=10 minutes)

#### General Partition (safe from contributor preemption) (`gpu-general`)

- Open to all users
- Includes all nodes purchased with shared funds (NSF MRI/DoIT)
- Jobs can be preempted after 3 days
- Preemption “grace” period of 600 seconds (=10 minutes)

#### General Partition (`gpu-contrib`)

- Cannot be used for jobs by any users, only available for viewing the list of preemptible nodes
- Includes all faculty nodes on the GPU cluster (pi\_X’s in the graphic)

#### Faculty-Specific Partitions(e.g, `pi_doit`)

- Contributors only
- Includes only the faculty-specific node(s)
- Jobs may be preempted by partition owners with GraceTime of 600s (=10min)

## Usage Examples

### Everyone Can Run

```bash
# Sample Job Granting a Short (5 minute) Interactive Session
srun --cluster=chip-gpu --time=5 --gres=gpu:1 --mem=500 --pty $SHELL

# Sample Job Querying NVIDIA-SMI
srun --cluster=chip-gpu --time=5 --gres=gpu:1 --mem=500 nvidia-smi
```

### Contributor Can Run

```powershell
# Faculty-specific partition sample Job Granting a Short (5 minute) Interactive Session
srun --cluster=chip-gpu --time=5 --gres=gpu:1 --mem=500 --account=pi_A --partition=pi_A --pty $SHELL
# Faculty-specific partition sample Job Querying NVIDIA-SMI
srun --cluster=chip-gpu --time=5 --gres=gpu:1 --mem=500 --account=pi_A --partition=pi_A nvidia-smi
```

Since the change in the Slurm model governing chip-gpu, contributor reservations are no longer supported.

For more information on how chip-gpu cluster contributors can access their specific GPU Hardware partitions, see this page: [Accessing PI GPU Partitions](https://umbc.atlassian.net/wiki/spaces/faq/pages/1606189059/Accessing+PI+GPU+Partitions)

> **Info:** 
>
> For more information about specific chip-cpu and chip-gpu node preemption policies per partition, visit this page: <https://umbc.atlassian.net/wiki/spaces/faq/pages/edit-v2/2618032129>
