---
page_id: "1335951387"
title: "Basic Slurm Commands"
breadcrumb: "UMBC HPCF - chip > Slurm > Basic Slurm Commands"
updated_at: "2025-08-21T15:58:03.808Z"
version: 23
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1335951387/Basic+Slurm+Commands"
---

# Basic Slurm Commands

**Table of Contents**

- [Job Submission and Resource Allocation](#BasicSlurmCommands-JobSubmissionandResourceAllocation)
  - [Flags and what they mean](#BasicSlurmCommands-Flagsandwhattheymean)
  - [Jobs, Tasks, CPU cores, and Nodes](#BasicSlurmCommands-Jobs,Tasks,CPUcores,andNodes)
    - [Example](#BasicSlurmCommands-Example)
  - [sbatch](#BasicSlurmCommands-sbatch)
  - [srun](#BasicSlurmCommands-srun)
    - [salloc](#BasicSlurmCommands-salloc)
- [Monitoring and Inspecting Jobs](#BasicSlurmCommands-MonitoringandInspectingJobs)
  - [squeue](#BasicSlurmCommands-squeue)
    - [sinfo](#BasicSlurmCommands-sinfo)
    - [scontrol](#BasicSlurmCommands-scontrol)
    - [sacct](#BasicSlurmCommands-sacct)
    - [sstat](#BasicSlurmCommands-sstat)
- [Managing and Controlling Jobs](#BasicSlurmCommands-ManagingandControllingJobs)
  - [scancel](#BasicSlurmCommands-scancel)
    - [scontrol hold <jobid>](#BasicSlurmCommands-scontrolhold<jobid>)
    - [scontrol release <jobid>](#BasicSlurmCommands-scontrolrelease<jobid>)
    - [scontrol requeue <jobid>](#BasicSlurmCommands-scontrolrequeue<jobid>)
- [Common sbatch Script Directives](#BasicSlurmCommands-CommonsbatchScriptDirectives)
- [Additional Resources](#BasicSlurmCommands-AdditionalResources)

Slurm provides a suite of commands to help users submit, monitor, and manage jobs on a compute cluster. Below is a reference for the most commonly used Slurm commands, with short descriptions and example usage. For more details and advanced options, see the linked documentation for each command.

## Job Submission and Resource Allocation

### Flags and what they mean

All the commands, i.e. srun, sbatch, and salloc require a set of flags (some of which are optional), and the values that they can take are as follows:

1. **--cluster**

   1. `chip-cpu`
   2. `chip-gpu`
2. **--account**

   1. pi\_<name of the principal investigator>
3. **--partition** (***only needed for chip-cpu***, as the chip-gpu does not have any partitions. Refer to [Chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage) for more details.)

   1. `general`
   2. `2018`
   3. `2021`
   4. `2024` (can only be accessed by contributing PIs)
4. **--qos** (refers to Quality of service, and is ***only needed for chip-cpu***. Refer to [chip-cpu QOS Restrictions](https://umbc.atlassian.net/wiki/spaces/faq/pages/1173389327/chip-cpu+QOS+Restrictions) for more details.)
5. **--time** (refers to the total amount of time the user wants to allocate for the job)

   1. in HH:MM:SS
6. **--mem** (refers to the upper bound on the CPU memory the user needs for that job from that node)

   1. the memory limit can be checked by concatenating the “free -h” command with the srun command for a particular node, and then the value should be a number representing the memory in MB.
7. **--cpus-per-task** (refers to the number of CPU cores the user wants to allocate to each task) - **Optional Flag**

   1. Defaults to 1 if the flag is not provided. Refer to [Cluster Specifications](https://umbc.atlassian.net/wiki/spaces/faq/pages/1289486353/Cluster+Specifications) for more details.
8. **--ntasks** (refers to the number of parallel tasks the user wants the job to run) - **Optional Flag**

   1. Defaults to 1 if the flag is not provided
9. **--ntasks-per-node** (specifies the maximum number of tasks to be ran on each allocated node) - **Optional Flag**

   1. Defaults to 1 if flag is not specified
10. **--nodes** (refers to the ***minimum*** number of worker nodes needed by the user to split the task into) - **Optional Flag**

    1. Defaults to 1 if the flag is not provided. Refer to [Cluster Specifications](https://umbc.atlassian.net/wiki/spaces/faq/pages/1289486353/Cluster+Specifications) for more details.
11. **--nodelist** (refers to the specific node the user wants to run their jobs on) - **Optional Flag**
12. **--constraint** (refers to some constraint specifying the one of many parameters on the compute node, such as the GPU cards on the node) - **Optional Flag**
13. **--gres** (refers to generic resources, and is ***only needed for chip-gpu***)

    1. `gpu:n`, where `n` refers o the number of GPU cards needed by the user
14. **--pty** (refers to allocating a pseudo-terminal, for running an interactive session, and is ***only needed for the*** `srun` ***command***)

    1. $SHELL
    2. Path to shell - ex: `/bin/bash`, `/bin/zsh`, etc

### Jobs, Tasks, CPU cores, and Nodes

Slurm organizes computational resources through a hierarchy of jobs and tasks:

1. Jobs: Container for all allocated resources that can span multiple compute node
2. Tasks: Individual units of execution within a job, each confined to a single compute node

When submitting work to Slurm, you specify:

1. The number of parallel tasks you need, and
2. The resources (CPUs, memory, GPUs) required for each task

Slurm then allocates the appropriate resources across one or more nodes to accommodate all your tasks.

The interaction between the `--cpus-per-task`, `--ntasks`, `--ntasks-per-node`, and `--nodes` flags is worth noting:

- `--cpus-per-task` - Specifies the number of CPU cores the user wants to allocate to each task
- `--ntasks` - Specifies the number of tasks the user wants each job to be split into
- `--ntasks-per-node` - Specifies the number of tasks to be ran on each allocated node
- `--nodes` - Specifies the ***minimum*** number of nodes to use for a job

#### Example

1. `--cpus-per-task` and `--ntasks`

   ```java
   #SBATCH --cpus-per-task=4
   #SBATCH --ntasks=5
   ```

   1. This job has 5 parallel tasks, each with 4 CPU cores (20 cores total)
   2. `--nodes` defaults to 1, so this job can run on a single node, or on multiple nodes (depending on current node availability)
2. `--cpus-per-task` and `--nodes`

   ```java
   #SBATCH --cpus-per-task=4
   #SBATCH --nodes=5
   ```

   1. This job has 4 CPU cores per task, and will run across a minimum of 5 nodes (20 cores total)
   2. Each task will run on **separate** nodes
3. `--cpus-per-task`, `--ntasks`, and `--nodes`

   ```java
   #SBATCH --cpus-per-task=4
   #SBATCH --ntasks=5
   #SBATCH --nodes=2
   ```

   1. This job has 4 CPU cores per task and 5 tasks (20 cores total) to be run across a minimum of 2 **separate** nodes
   2. The 5 tasks will be divided between 2 (or more) nodes
4. `--cpus-per-task`, `--ntasks`, `--ntasks-per-node`, and `--nodes`

   ```java
   #SBATCH --cpus-per-task=4
   #SBATCH --ntasks=5
   #SBATCH --ntasks-per-node=2
   #SBATCH --nodes=2
   ```

   1. This job has 4 CPU cores per task and 5 tasks (20 cores total) to be run across a **minimum** of 2 **separate** nodes
   2. However, this job only allows to 2 tasks per node, so a third node will be allocated for the remaining task

> **Info:** 
>
> ```java
> #SBATCH --cpus-per-task=4
> #SBATCH --ntasks=5
> #SBATCH --nodes=6
> ```
>
> In the example above, since slurm cannot run 5 tasks on 6 nodes, as each task has to be confined to a single node, it will set `--nodes` to `5`, and show the following message before allocating the resources:
>
> `srun: warning: can't run 5 processes on 6 nodes, setting nodes to 5`
>
> To avoid the warning, ensure that the number of nodes requested `--nodes` is less than or equal to the number of tasks `--ntasks`.

### sbatch

Using the sbatch command, a user can take a bash script as its input and execute a series of tasks using the compute resources. Functionally, it does the same thing as the **srun** command, but it does not let the user do so in an interactive way like the **srun** command does.

Create a file (ending with the extension .slurm) using your favorite text editor that should look like the following:

```java
[user@chip ~]$ cat sbatchTest.slurm 
#!/bin/bash

#SBATCH --cluster=chip-cpu 
#SBATCH --mem=500
#SBATCH --time=1000 
#SBATCH --qos=long 
#SBATCH --account=pi_doit
#SBATCH --partition=general 
python test.py 

[user@chip ~]$ sbatch sbatchTest.slurm
```

As shown above, after the file is created, run the sbatch command to submit the job to the cluster.

### srun

Run a command or script interactively or within a job allocation.

```java
srun --pty bash
```

- Launch a parallel job step inside a script:

  ```java
  srun ./my_parallel_program
  ```

1. --cluster, which should be set to

   1. chip-cpu
2. --account, which should be set to

   1. pi\_<name of the principal investigator> (as described above)
3. --partition
4. --qos
5. --time
6. --mem
7. --pty

1. --cluster, which should be set to

   1. chip-gpu
2. --account, which should be set to

   1. pi\_<name of the principal investigator> (as described above)
3. --mem
4. --time
5. --gres
6. --pty

These slurm commands require special “flags” that modify the way they work. Very simple examples that will be explained in more detail elsewhere are given below

```java
[regularUser1@chip ~]$ srun -M chip-gpu --time=1 --mem=1 --gres=gpu:1 hostname
srun: job 8675309 queued and waiting for resources
srun: job 8675309 has been allocated resources
g24-03
```

```java
[regularUser1@chip ~]$ srun -M chip-cpu --time=1 --mem=1 --partition=general --qos=short hostname
c18-01
```

More information about srun: [How do I run an interactive job?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1134264329/How+do+I+run+an+interactive+job)

#### **salloc**

The salloc command can be used to allocate the specified computing resources to an user, and hence the usage is similar to that of srun but without the command the users needs to run once the resources have been allocated, e.g.

- ```java
  salloc --cluster=chip-cpu --account=pi_doit --partition=general --qos=normal --time=1:00:00 --mem=5000
  ```

## Monitoring and Inspecting Jobs

### **squeue**

View jobs in the queue (pending, running, etc.).

- ```java
  squeue
  ```
- Show only your jobs:

  ```java
  squeue -u <your_username>
  ```

Running `squeue` by itself is not recommended. Be sure to specify the cluster as noted above.

Below is a sample output of running `squeue -M chip-cpu` to see the jobs running on the chip-cpu resources.

```java
[regularUser1@chip ~]# squeue -M chip-cpu
CLUSTER: chip-cpu
             JOBID PARTITION     NAME        USER  ST       TIME  NODES NODELIST(REASON)
             1116      2021      demo regularUser1  R        7:02      1  c18-01
             1210      2018      demo regularUser2  R        2:01      1  c18-02
```

Above, we see two jobs making use of two different CPU nodes (c18-01 and c18-02). Both jobs have been running for only a few minutes.

Below is a sample output of running `squeue -M chip-gpu` to see the jobs running on the chip-cpu resources.

```java
[regularUser1@chip ~]# squeue -M chip-gpu
CLUSTER: chip-cpu
             JOBID PARTITION     NAME        USER  ST             TIME  NODES NODELIST(REASON)
             1116      gpu      demo regularUser2  R        1-04:22:01      1  g20-01
```

Above we see just one job making use of one GPU node (g20-01). The job has been running for over a day.

#### **sinfo**

Display the status of cluster nodes and partitions.

- ```java
  sinfo
  ```

You can often “get away with” running `sinfo` by itself. It is best practice to always specify the cluster(s) as noted above.

```java
[regularUser1@chip ~]# sinfo -M chip-cpu,chip-gpu
CLUSTER: chip-cpu
PARTITION AVAIL  TIMELIMIT  NODES  STATE NODELIST
2024         up   infinite      1    mix c24-05
2024         up   infinite      9  alloc c24-[01-04,06-10]
2024         up   infinite     41   idle c24-[11-51]
2021         up   infinite     18    mix c21-[01-18]
2018         up   infinite     35    mix c18-[01,05,08-13,15-41]
2018         up   infinite      2  alloc c18-[14,42]
general      up   infinite     53    mix c18-[01,05,08-13,15-41],c21-[01-18]
general      up   infinite      2  alloc c18-[14,42]

CLUSTER: chip-gpu
PARTITION AVAIL  TIMELIMIT  NODES  STATE NODELIST
gpu*         up   infinite      1   resv g24-08
gpu*         up   infinite     21    mix g20-[01-10,13],g24-[01-07,09-11]
gpu*         up   infinite      2   idle g20-[11-12]
[regularUser1@chip ~]#
```

Above we see all of the cluster compute resources, separated by the type of resource (chip-cpu or chip-gpu). See the man page for [sinfo](https://slurm.schedmd.com/sinfo.html) for more detailed information.

#### **scontrol**

Show detailed information about a specific job.

- ```java
  scontrol show job <jobid>
  ```

#### **sacct**

Show accounting information for jobs (historical and current).

- ```java
  sacct -u <your_username>
  ```

```java
[regularUser1@chip ~]$ sacct
JobID           JobName  Partition    Account  AllocCPUS      State ExitCode 
------------ ---------- ---------- ---------- ---------- ---------- -------- 
8675309        hostname        gpu    pi_doit          1  COMPLETED      0:0
58041          hostname               pi_doit          1  COMPLETED      0:0
```

In cases where a job submission fails, `sacct` can be helpful in understanding what might have happened.

#### **sstat**

Display status information for running jobs.

- ```java
  sstat --format=AveCPU,AveRSS -j <jobid>
  ```

## Managing and Controlling Jobs

### **scancel**

Ensure you specify the cluster your job is running on in your scancel command using `-M chip-[cpu,gpu]` or `--cluster=chip-[cpu,gpu]`

Cancel a running or pending job.

- ```java
  scancel -M chip-cpu <jobid>
  ```
- Cancel all your jobs:

  ```java
  scancel -M chip-cpu -u <your_username>
  ```

```java
[regularUser1@chip ~]# squeue -M chip-cpu
CLUSTER: chip-cpu
             JOBID PARTITION     NAME        USER  ST       TIME  NODES NODELIST(REASON)
             1116      2021      demo regularUser1  R        7:02      1  c18-01
             1210      2018      demo regularUser2  R        2:01      1  c18-02
[regularUser1@chip ~]# scancel -M chip-cpu 1116
[regularUser1@chip ~]# squeue -M chip-cpu
CLUSTER: chip-cpu
             JOBID PARTITION     NAME        USER  ST       TIME  NODES NODELIST(REASON)
             1210      2018      demo regularUser2  R        2:01      1  c18-02
```

Above we can see that the `scancel` command was used to cancel slurm job with ID 1116.

A user can’t cancel the jobs of another user.

#### **scontrol hold <jobid>**

Place a job on hold (pause it in the queue).

#### **scontrol release <jobid>**

Release a held job.

#### **scontrol requeue <jobid>**

Requeue a job (cancel and resubmit).

## Common sbatch Script Directives

When writing a batch script for `sbatch`, you can specify resource requests and job options using `#SBATCH` directives:

```java
#!/bin/bash
#SBATCH --job-name=myjob 
#SBATCH --cluster=chip-cpu 
#SBATCH --mem=500
#SBATCH --time=1000 
#SBATCH --qos=long 
#SBATCH --account=pi_doit
#SBATCH --partition=general 
python test.py
```

## Additional Resources

- <https://slurm.schedmd.com/quickstart.html>
- <https://manpages.ubuntu.com/manpages/focal/man1/slurm-wlm.1.html>
- [More about the srun, sbatch, and salloc commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1266647043/More+about+the+srun+sbatch+and+salloc+commands)

**Tip:** Replace `<your_username>` and `<jobid>` with your actual username and job ID.
