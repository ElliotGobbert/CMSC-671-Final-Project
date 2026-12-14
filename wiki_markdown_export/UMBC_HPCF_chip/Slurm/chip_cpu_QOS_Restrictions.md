---
page_id: "1173389327"
title: "chip-cpu QOS Restrictions"
breadcrumb: "UMBC HPCF - chip > Slurm > chip-cpu QOS Restrictions"
updated_at: "2025-08-12T17:21:13.614Z"
version: 6
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1173389327/chip-cpu+QOS+Restrictions"
---

# chip-cpu QOS Restrictions

On the chip-cpu slurm cluster, a variety of “queues” exist. This is shorthand for a “QOS” or Quality-of-Service. A job running on chip-cpu must specify a QOS. The choice of QOS may place various restrictions on slurm allocation runtime, requestable nodes, requestable cores, and so on.

Further, some QOSs are partition-dependent. That is, some partitions grant access to a set of QOSs and other partitions do not.

**General Partition QOSs**

These QOSs are only available across the general partition of chip-cpu.

**Contributor Partition QOSs**

These QOSs are only available on hardware partitions dedicated to contributing groups.

| **QOS Name** | **Time Limit (DD-HH:MM:SS)** | **CPU Core Limit Per Account** | **Accessible by** |
| --- | --- | --- | --- |
| QOSs Available to `chip-cpu` partitions: `general`, `2018`, `2021` | | | |
| short | 00-01:00:00 | 2944 | Everyone |
| normal | 00-04:00:00 | 1280 | Everyone |
| medium | 01-00:00:00 | 640 | Everyone |
| long | 05-00:00:00 | 256 | Everyone |
| Available QOS to `chip-cpu` partitions: `2024`, `contrib`, `match` | | | |
| shared | 14-00:00:00 | 2944 | Contributors, only |
| Available QOS to `chip-cpu` partitions: `${contributingGroupName}` | | | |
| ${contributingGroupName} (e.g., pi\_A, pi\_B, … ) | Unlimited | Unlimited | Specific Contributors (e.g., only pi\_A can access pi\_A) |

> **Info:** 
>
> Chip partitions can be found here: [Chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage#chip-cpu-Cluster)
