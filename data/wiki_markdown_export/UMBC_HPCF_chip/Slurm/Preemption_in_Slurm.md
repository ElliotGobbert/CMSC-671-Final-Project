---
page_id: "2618032129"
title: "Preemption in Slurm"
breadcrumb: "UMBC HPCF - chip > Slurm > Preemption in Slurm"
updated_at: "2026-11-02T14:20:47.020Z"
version: 4
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/2618032129/Preemption+in+Slurm"
---

# Preemption in Slurm

### What is preemption?

Preemption occurs when a contributing PI group attempts to run a job on their contributed node(s) while other users, who are not in the contributors PI group, are currently utilizing the nodes' resources. This causes the running job to be preempted, allowing the contributing group priority access to their contributed node.

For the chip cluster, the default option once a job is preempted is to requeue the job. This can be found using this command:

```java
 scontrol show config --cluster=<clusterName>
```

This will show the preemption mode (default to **REQUEUE**) and other preemption-based configurations that could be helpful for users to see.

![Screenshot 2026-09-28 120937.png](https://umbc.atlassian.net/wiki/download/attachments/2618032129/Screenshot%202026-09-28%20120937.png?api=v2)

### **How can I tell if my job has been preempted?**

There are many different commands that can be used to find out if your job was preempted. Some ways of telling if your job is preempted is to check various outputs for the **PREEMPTED** or **PR** flags, depending on the command used.

**Option 1:**

The first command that can be run that allows users to see if the submitted job was preempted would be

```java
scontrol show job <jobID> --cluster=<clusterName>
```

This would allow users to see many useful outputs, such as exit codes, requeue status, and JobState, which would directly tell users if the job is currently preempted. The JobState output would be **PREEMPTED** if the job was preempted.

![Screenshot 2026-10-05 115550.png](https://umbc.atlassian.net/wiki/download/attachments/2618032129/Screenshot%202026-10-05%20115550.png?api=v2)

**Option 2:**

The next command that can be used for the same purpose is

```java
sacct -j <jobID> --cluster=<clusterName> --format=JobID,Jobname,State,ExitCode
```

This command outputs a less verbose response and is nicer to view than the **scontrol** command. Like the previous command, expect a **PREMPTED** State if the job was preempted.

![Screenshot 2026-10-05 115916.png](https://umbc.atlassian.net/wiki/download/attachments/2618032129/Screenshot%202026-10-05%20115916.png?api=v2)

**Option 3:**

Some other commands that can be used to show preemption is the simple command

```java
squeue --me
squeue --cluster=<clusterName>
squeue -M <clusterName>
```

This is useful to check multiple different queued/running jobs that your user has for preemption. This output for preemption is slightly different, as the State is abbreviated to ST, so the preemption output is **PR**.

![Screenshot 2026-10-05 120639.png](https://umbc.atlassian.net/wiki/download/attachments/2618032129/Screenshot%202026-10-05%20120639.png?api=v2)

**What can be preempted?**

On **chip-cpu**, contributing groups are able to access the contrib partition. Every contributor also has a hardware partition named after the contributing group (e.g., `pi_doit` has the `pi_doit` partition). Any contributor may run on any machine within the `contrib` partition. A job running on hardware dedicated to a specific contributor (e.g., `pi_doit`) may be preempted by a member of that contributor’s group. Once a job is selected for preemption by Slurm, the job has 10 minutes to run before Slurm sends the signal to interrupt the job. Only certain c24 nodes are used for contributing groups, so the rest are able to be freely used without preemption.

```java
contrib
├── 2024 (Contributors only)
│   ├── match (No preemption)
│   ├── piA (Preemptable by piA users)
│   ├── piB (Preemptable by piB users)
│   └── piC (Preemptable by piC users)
general (Everyone, no preemption)
├── 2021
└── 2018
```

On **chip-gpu**, every contributor also has a hardware partition named after the contributing group (e.g., `pi_doit` has the `pi_doit` partition). Any user may run jobs on these machines via the `gpu` partition, a job running on hardware dedicated to a specific contributor (e.g., `pi_doit`) may be preempted by a member of that contributor’s group. Once a job is selected for preemption by Slurm, the job has 10 minutes to run before Slurm sends the signal to interrupt the job. Users wishing to avoid this contributor preemption may charge the `gpu-general` partition. Only certain g24 nodes are used for contributing groups, so the rest are able to be used without preemption until the 3 day period expires. If the job is running for over 3 days, then it is possible to get preempted, but not guaranteed.

```java
gpu
├── Faculty-Contributed Partitions
│   ├── pi_A (Preemptable by pi_A users)
│   ├── pi_B (Preemptable by pi_B users)
│   ├── pi_C (Preemptable by pi_C users)
│   ├── pi_D (Preemptable by pi_D users)
│   ├── pi_E (Preemptable by pi_E users)
│   └── pi_F (Preemptable by pi_F users)
└── General (Everyone, no preemption, except after 3 days running the same job)
    └── Default GPU Partition
```

> **Info:** 
>
> Note: For more information on the Exit Codes and what they mean, go to the [HPC Exit Codes](https://umbc.atlassian.net/wiki/spaces/faq/pages/2469855245/HPC+Exit+Codes) wiki page to find out. For more info on general partition information and pictured diagrams, visit the <https://umbc.atlassian.net/wiki/spaces/faq/pages/edit-v2/1249509377> wiki page.
