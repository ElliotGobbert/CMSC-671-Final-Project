---
page_id: "1354399761"
title: "Common Slurm Errors"
breadcrumb: "UMBC HPCF - chip > Slurm > Common Slurm Errors"
updated_at: "2025-08-13T19:36:37.617Z"
version: 5
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1354399761/Common+Slurm+Errors"
---

# Common Slurm Errors

Page Contents

- [Invalid Values or Formats for flags](https://umbc.atlassian.net/wiki/spaces/faq/pages/edit-v2/1354399761#Invalid-Values-or-Formats-for-flags)
- [Formatting Error when writing flags and their values](https://umbc.atlassian.net/wiki/spaces/faq/pages/edit-v2/1354399761#Formatting-Error-when-writing-flags-and-their-values)
- [Invalid Combination of flags](https://umbc.atlassian.net/wiki/spaces/faq/pages/edit-v2/1354399761#Invalid-Combination-of-flags)
- [Invalid Node Configurations](https://umbc.atlassian.net/wiki/spaces/faq/pages/edit-v2/1354399761#Invalid-Node-Configurations)

Related Pages

- [Chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage)

- [More about the srun, sbatch, and salloc commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1266647043/More+about+the+srun+sbatch+and+salloc+commands)
- [Basic Slurm Commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1335951387/Basic+Slurm+Commands)
- [chip-cpu QOS Restrictions](https://umbc.atlassian.net/wiki/spaces/faq/pages/1173389327/chip-cpu+QOS+Restrictions)

The examples below document common errors that an user would encounter when trying to submit interactive slurm jobs to the chip cluster using the `srun` command. Note that the same errors would be encountered when the erroneous flags and/or their erroneous values are provided in an sbatch file or an salloc command (refer to the [More about the srun, sbatch, and salloc commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1266647043/More+about+the+srun+sbatch+and+salloc+commands) page to learn more).

# Invalid Values or Formats for flags

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: The account flag value is invalid (ex: pi\_abcd is not a valid PI group on chip)

```java
[user1@chip ~]$ srun --cluster=chip-cpu --account=pi_abcd --partition=general --qos=normal --time=1:00:00 --mem=50000M --pty $SHELL
srun: error: Unable to allocate resources: Invalid account or account/partition combination specified
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Provide a valid name for the `--account` flag. To check which PI group(s) an user belongs to, they can run the `groups` command once SSHed into chip.

Providing the incorrect value for the `--partition` flag can also raise the same error. Refer to the [Chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage) for more details on allowed values for the `--partition` flag. See the example below.

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: Invalid combination of values for the `--account` and `--partition` flags.

```java
[user1@chip ~]$ srun --cluster=chip-cpu --account=pi_group2 --partition=2024 --qos=normal --time=01:00:00 --mem=5000 --pty $SHELL
srun: error: Unable to allocate resources: Invalid account or account/partition combination specified
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Since `pi_group2` isn’t a contributor, they cannot access the 2024 partition, and it is an invalid combination of values for the `--account` and `--partition` flags. To access the 2024 partition, the `--account` flag should be set to a value corresponding to PI who is a contributor.

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: Invalid Partition Specification

```java
[user1@chip ~]$ srun --cluster=chip-cpu --account=pi_group --partition=new --qos=normal --cpus-per-task=4 --time=1:
00:00 --mem=50000M --pty $SHELL
srun: error: invalid partition specified: new
srun: error: Unable to allocate resources: Invalid partition name specified
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Provide the allowed values for the `--partition` flag. Refer to the [Chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage) to learn more.

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: The time requested exceeds the allowed limit.

```java
[user1@chip ~]$ srun --cluster=chip-cpu --account=pi_group --partition=general --qos=normal --time=1111:00:00 --mem=50000M --pty $SHELL
srun: error: QOSMaxWallDurationPerJobLimit
srun: error: Unable to allocate resources: Job violates accounting/QOS policy (job submit limit, user's size and/or time limits)
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Provide an amount of time based on the value for the `--qos` flag, which can be found in the [chip-cpu QOS Restrictions](https://umbc.atlassian.net/wiki/spaces/faq/pages/1173389327/chip-cpu+QOS+Restrictions) page, e.g. when the value for the `--qos` flag is `normal`, the upper bound on the amount of time requested is 4 hours or `--time=04:00:00`

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: Invalid Time Specification

```java
[user1@chip ~]$ srun --cluster=chip-cpu --account=pi_group --partition=general --qos=normal --time=1h30m --mem=50000M --pty $SHELL
srun: error: Invalid --time specification
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Provide the amount of time in either:

1. HH:MM:SS: `--time=01:30:00` - To request 1 hour, 30 minutes, or
2. Minutes: `--time=90` - To request 90 minutes, or
3. Days-Hours: `--time=1-12:00:00` - To request 1 day, 12 hours.

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: Invalid Memory Specification

```java
[user1@chip ~]$ srun --cluster=chip-cpu --account=pi_group --partition=general --mem=8GB --time=01:00:00 --pty $SHELL
srun: error: Invalid memory specification
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Provide units for memory in either:

1. `M` - For megabytes, `--mem=8000M`
2. `G` - For gigabytes, `--mem=8G`
3. No units - Defaults to megabytes, `--mem=8000`

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: Invalid Cluster Specification

```java
[user1@chip ~]$ srun --cluster=chip-cpu-gpu --account=pi_group --partition=general --qos=normal --cpus-per-task=4 --time=1:00:00 --mem=50000M --pty $SHELL
srun: error: No cluster 'chip-cpu-gpu' known by database.
srun: error: 'chip-cpu-gpu' can't be reached now, or it is an invalid entry for --cluster.  Use 'sacctmgr list clusters' to see available clusters.
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Provide the allowed values for the `--cluster` flag, which are

1. `chip-cpu`, or
2. `chip-gpu`

---

# Formatting Error when writing flags and their values

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: An extra space was provided on either side of the equal to sign between the name of the flag and the value of the flag for the cluster flag. This is true for all flags.

```java
[user1@chip ~]$ srun --cluster = chip-cpu --account=pi_group --partition=general --qos=normal --time=01:00:00 --mem=50000M --pty $SHELL
srun: error: No cluster '=' known by database.
srun: error: '=' can't be reached now, or it is an invalid entry for --cluster.  Use 'sacctmgr list clusters' to see available clusters.
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Remove the extra spaces between the name of the flag, i.e. `--cluster`, the equal to sign, and the value of the flag, i.e. `chip-cpu`. After removal, it should look like `--cluster=chip-cpu`.

---

# Invalid Combination of flags

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: The `--gres` flag was provided for requesting CPU resources, which is an invalid request.

```java
[user1@chip ~]$ srun --cluster=chip-cpu --account=pi_group --partition=general --gres=gpu:1 --qos=normal --time=01:00:00 --mem=50000M --pty $SHELL
srun: error: Unable to allocate resources: Invalid generic resource (gres) specification
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Remove the `--gres` flag and its value when requesting CPU resources on chip, i.e. when `--cluster=chip-cpu`. The `--gres` flag should be provided only when requesting a GPU resource, i.e. when the value for the `--cluster` flag is `chip-gpu`.

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: The `--partition` flag or the `--qos` flag or both those flags were provided for requesting GPU resources, and this is an invalid request. The `--partition` and `--qos` flags should only be provided when requesting a CPU resource, i.e. when the value for the `--cluster` flag is `chip-cpu`.

```java
[user1@chip ~]$ srun --cluster=chip-gpu --account=pi_group --partition=general --gres=gpu:1 --time=01:00:00 --mem=50000M --pty $SHELL
srun: error: invalid partition specified: general
srun: error: Unable to allocate resources: Invalid partition name specified
```

```java
[user1@chip ~]$ srun --cluster=chip-gpu --account=pi_group --gres=gpu:1 --qos=normal --time=01:00:00 --mem=50000M --pty $SHELL
srun: error: Unable to allocate resources: Invalid qos specification
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Remove `--partition=general` flag and its value from the first example, and remove `--qos=normal` flag and its value from the second example.

---

# Invalid Node Configurations

It is to be noted that there are a large number of ways the below error (`srun: error: Unable to allocate resources: Requested node configuration is not available`) can be generated, and it depends on the combinations of values for the `--mem`, `--cpus-per-task`, `--gres`, `--nodes`, and `--constraint` flags.

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: The CPU memory requested is beyond the value permitted.

```java
[user1@chip ~]$ srun --cluster=chip-cpu --account=pi_group --partition=general --qos=normal --time=1:00:00 --mem=50000G --pty $SHELL
srun: error: Memory specification can not be satisfied
srun: error: Unable to allocate resources: Requested node configuration is not available
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Provide a value for the CPU memory that is within the limits of what is available for a given worker node. Refer to the [Cluster Specifications](https://umbc.atlassian.net/wiki/spaces/faq/pages/1289486353/Cluster+Specifications) to learn more about the allowed values for CPU memory.

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: The number of CPU cores requested is not available on any node (it is too large).

```java
[user1@chip ~]$ srun --cluster=chip-cpu --account=pi_group --partition=general --qos=normal --cpus-per-task=999 --time=1:00:00 --mem=50000M --pty $SHELL
srun: error: Unable to allocate resources: Requested node configuration is not available
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Provide a value for the number of CPU cores that is within the limits of what is available for the chip cluster. Refer to the [Cluster Specifications](https://umbc.atlassian.net/wiki/spaces/faq/pages/1289486353/Cluster+Specifications) to learn more about the allowed values for the number of CPU cores.

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: The number of GPU cards requested is not available on any node (it is too large).

```java
[user1@chip ~]$ srun --cluster=chip-gpu --account=pi_group --cpus-per-task=4 --gres=gpu:14 --time=1:00:00 --mem=50000M --pty $SHELL
srun: error: Unable to allocate resources: Requested node configuration is not available
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Provide a value for the number of GPU cards that is within the limits of what is available for the chip cluster. Refer to the [Cluster Specifications](https://umbc.atlassian.net/wiki/spaces/faq/pages/1289486353/Cluster+Specifications) to learn more about the allowed values for the number of GPU cards.

![(error)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/error.png) **Error**: The number of GPU cards requested is not available on the type of node requested (identified by the type of GPU card requested).

```java
[user1@chip ~]$ srun --cluster=chip-gpu --account=pi_group --cpus-per-task=4 --gres=gpu:5 --constraint=L40S --time=1:00:00 --mem=50000M --pty $SHELL
srun: error: Unable to allocate resources: Requested node configuration is not available
```

![(tick)](https://umbc.atlassian.net/wiki/s/456158645/6452/fd26bcf2d2cd3375b8383e068334c839f2c9981e/_/images/icons/emoticons/check.png) **Resolution**: Provide a value for the number of GPU cards that is compatible with the type of node specified by the GPU card. In this case, for all nodes containing `L40S` GPU cards, which the user requested, there are only `4` GPU cards available per node. Hence the value of the `--gres` flag should be no more than `gpu:4`. Nodes with different GPU architectures can have different amounts of GPUs per node. Refer to the [Cluster Specifications](https://umbc.atlassian.net/wiki/spaces/faq/pages/1289486353/Cluster+Specifications) to verify the maximum number of GPUs for your target hardware.
