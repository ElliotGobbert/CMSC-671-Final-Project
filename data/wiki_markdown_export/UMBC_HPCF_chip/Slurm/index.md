---
page_id: "1033142321"
title: "Slurm"
breadcrumb: "UMBC HPCF - chip > Slurm"
updated_at: "2025-10-07T15:53:51.554Z"
version: 47
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1033142321/Slurm"
---

# Slurm

**Table of Contents:**

- [What is Slurm?](#Slurm-WhatisSlurm?)
  - [How to use Slurm: Basic Commands](#Slurm-HowtouseSlurm:BasicCommands)
  - [Chip Slurm Usage Rules](#Slurm-ChipSlurmUsageRules)
    - [Slurm Accounts vs. Users](#Slurm-SlurmAccountsvs.Users)
    - [Related Topics](#Slurm-RelatedTopics)
- [Back to Main Page](#Slurm-BacktoMainPage)

**Related Articles:**

- [chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage)
- [Basic Slurm Commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1335951387/Basic+Slurm+Commands)
- [How do I run an interactive job?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1134264329/How+do+I+run+an+interactive+job)
- [chip-cpu QOS Restrictions](https://umbc.atlassian.net/wiki/spaces/faq/pages/1173389327/chip-cpu+QOS+Restrictions)
- [More about the srun, sbatch, and salloc commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1266647043/More+about+the+srun+sbatch+and+salloc+commands)
- [How do I request GPU memory?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1321664513/How+do+I+request+GPU+memory)
- [Common Errors running Python and Spark in Parallel computing](https://umbc.atlassian.net/wiki/spaces/faq/pages/1331462152/Common+Errors+running+Python+and+Spark+in+Parallel+computing)
- [Common Slurm Errors](https://umbc.atlassian.net/wiki/spaces/faq/pages/1354399761/Common+Slurm+Errors)
- [Apptainer on chip (via Slurm)](https://umbc.atlassian.net/wiki/spaces/faq/pages/1398407192/Apptainer+on+chip+via+Slurm)
- [Best Practices: Environment Setup in Slurm sbatch Scripts vs .bashrc](https://umbc.atlassian.net/wiki/spaces/faq/pages/2195783710/Best+Practices+Environment+Setup+in+Slurm+sbatch+Scripts+vs+.bashrc)
- [HPC Exit Codes](https://umbc.atlassian.net/wiki/spaces/faq/pages/2469855245/HPC+Exit+Codes)
- [How to Receive Slurm Updates via Email](https://umbc.atlassian.net/wiki/spaces/faq/pages/2577235969/How+to+Receive+Slurm+Updates+via+Email)
- [Preemption in Slurm](https://umbc.atlassian.net/wiki/spaces/faq/pages/2618032129/Preemption+in+Slurm)
- [Scheduling Recurring Jobs with Scrontab](https://umbc.atlassian.net/wiki/spaces/faq/pages/2712731655/Scheduling+Recurring+Jobs+with+Scrontab)

# What is Slurm?

**Slurm** (Simple Linux Utility for Resource Management) is a **free and open-source workload manager and job scheduler** widely used in high-performance computing (HPC) environments, including many of the world’s top supercomputers. On chip, Slurm manages how computational jobs are submitted, scheduled, and run across the cluster. It performs three primary functions:

- **Allocating resources:** Grants users access to compute nodes (CPUs, GPUs, memory) for a specified period so they can perform work.
- **Job execution and monitoring:** Provides a framework for starting, running, and tracking jobs, including parallel and batch workloads.
- **Queue management:** Arbitrates resource contention by managing a queue of pending jobs and deciding which jobs run when and where.

Slurm is highly scalable, fault-tolerant, and configurable, making it suitable for clusters of all sizes. For more background, see [Slurm on Wikipedia](https://en.wikipedia.org/wiki/Slurm_Workload_Manager) or the [official Slurm documentation](https://slurm.schedmd.com/overview.html).

---

## **How to use Slurm: Basic Commands**

You can access resources by interacting with our workload manager, Slurm. Here is more information on Basic Slurm Commands:

[Basic Slurm Commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1335951387/Basic+Slurm+Commands)

## Chip Slurm Usage Rules

Our cluster's compute resources are divided into two categories: **chip-cpu** and **chip-gpu**. These are then each subdivided into partitions, in which only certain users can access certain partitions of hardware. Each partition and CPU/GPU requires specific options when using `srun` or `sbatch`.

### Slurm Accounts vs. Users

It's important to understand the distinction between Slurm **accounts** and **users**. An account is a group that a user (you) belongs to.

An overview of which types of accounts can run on what can be found here:

[chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage)

---

### **Related Topics**

- [How do I run an interactive job?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1134264329/How+do+I+run+an+interactive+job)
- [chip-cpu QOS Restrictions](https://umbc.atlassian.net/wiki/spaces/faq/pages/1173389327/chip-cpu+QOS+Restrictions)
- [chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage)
- [More about the srun, sbatch, and salloc commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1266647043/More+about+the+srun+sbatch+and+salloc+commands)
- [Basic Slurm Commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1335951387/Basic+Slurm+Commands)

# [Back to Main Page](https://umbc.atlassian.net/wiki/spaces/faq/pages/1082589207/UMBC+HPCF+-+chip)
