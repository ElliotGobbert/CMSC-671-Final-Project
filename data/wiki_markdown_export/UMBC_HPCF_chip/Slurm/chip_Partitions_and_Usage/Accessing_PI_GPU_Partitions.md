---
page_id: "1606189059"
title: "Accessing PI GPU Partitions"
breadcrumb: "UMBC HPCF - chip > Slurm > chip Partitions and Usage > Accessing PI GPU Partitions"
updated_at: "2026-10-30T14:00:28.496Z"
version: 6
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1606189059/Accessing+PI+GPU+Partitions"
---

# Accessing PI GPU Partitions

## Overview

We no longer generate Slurm reservations for GPU machines.

**Why the change?** Look here:<https://my3.my.umbc.edu/groups/hpcf/posts/152071>.  
Instead of making ad-hoc reservations, contributors now gain **permanent priority** on those GPU machines that their PI group helped pay for (via the PI’s partition).  
For example, when your PI group is named `pi_Steve`, you should charge your jobs to `--partition=pi_Steve` (on the chip-gpu cluster) to take advantage of your contributor priority.

For example, if you are part of **Dr. Steve’s research group**, your jobs should use the partition:

```java
pi_Steve
```

Running jobs through your PI’s partition ensures a higher scheduling priority on the GPU nodes associated with your group’s contribution.

## Example Commands

#### Basic Command

An example that will *almost* guarantee access to your group’s GPU nodes over other users:

```java
srun --cluster=chip-gpu --gres=gpu:0 --mem=100 --partition=pi_Steve --time=20 hostname
```

You should adjust the GPU count (`--gres`), memory (`--mem`), and time (`--time`) according to your workload needs.

#### Requesting a Specific GPU Type

The `pi_Steve` partition includes two GPU nodes:

| Node | GPU Type |
| --- | --- |
| g24-01 | L40S |
| g24-09 | H100 |

If you want to ensure your job runs on a specific GPU type (e.g., H100), include a constraint flag:

```java
srun --cluster=chip-gpu --gres=gpu:1 --mem=100 --partition=pi_Steve --time=20 --constraint=H100 hostname
```

This command will request one GPU on an H100 node within your PI partition.

> **Info:** 
>
> ### **Shared Ownership Note**

> **Important:**  
> Some GPU nodes are co-owned by multiple PI groups.  
> For instance, the **H100 node (g24-09)** is jointly funded by `pi_Basil` and `pi_Steve`.
>
> If a user from `pi_Basil` is actively using that node, a user from `pi_Steve` will **not automatically have priority** over them. Even co-owners must wait if all resources on the shared node are occupied. Ownership gives **access**, not **priority** over the other co-owner’s running jobs.
>
> However, a few nuances:
>
> - If the node has, say, **8 GPUs**, and Basil’s job is only using 4, Steve’s job could still start using the other 4.
> - If Basil’s job uses all GPUs, then Steve’s job must wait.
