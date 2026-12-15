---
page_id: "1418330113"
title: "Quick Run Guide: How to run things on chip, with/without parallelism, with different compilers, etc."
breadcrumb: "UMBC HPCF - chip > Tutorials > Quick Run Guide: How to run things on chip, with/without parallelism, with different compilers, etc."
updated_at: "2025-10-31T14:19:50.372Z"
version: 2
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1418330113/Quick+Run+Guide+How+to+run+things+on+chip+with+without+parallelism+with+different+compilers+etc."
---

# Quick Run Guide: How to run things on chip, with/without parallelism, with different compilers, etc.

---

- [Introduction](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-Introduction)
- [Files needed for this tutorial](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-Filesneededforthistutorial)
  - [Serial Example (SLURM script & Source Code)](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-SerialExample(SLURMscript&SourceCode))
  - [Parallel Example (SLURM script & Source Code)](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-ParallelExample(SLURMscript&SourceCode))
- [Compile and Run in Interactive Session](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-CompileandRuninInteractiveSession)
  - [Compile Programs](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-CompilePrograms)
  - [Run Programs](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-RunPrograms)
    - [Try Using mpirun](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-TryUsingmpirun)
- [Run with SLURM Script](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-RunwithSLURMScript)
  - [Run MPI with Multiple Nodes](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-RunMPIwithMultipleNodes)
  - [Dividing the Workload Further](#QuickRunGuide:Howtorunthingsonchip,with/withoutparallelism,withdifferentcompilers,etc.-DividingtheWorkloadFurther)

---

# Introduction

This tutorial is a quick start guide to introduce you to the concepts of running software on chip interactively, or via SLURM scripts, along with how to run your code in parallel. For more in depth tutorials on these concepts see the following:

- <https://umbc.atlassian.net/wiki/x/C4CMT>
- <https://umbc.atlassian.net/wiki/x/ZoAITw>

Before starting this tutorial make sure you are familar with the concepts in <https://umbc.atlassian.net/wiki/x/R4BPQg>.

> **Info:** 
>
> **NOTE:** Whenever you see “userid” this is a dummy username used in the tutorial. When you work through the tutorial, make sure to substitute your username in the relevant places. Similarly, for “pi\_userid” this is a dummy PI account name. Please make sure you are referring to the PI account for your case.

# Files needed for this tutorial

Create a folder on chip and upload the following files for this tutorial (see <https://umbc.atlassian.net/wiki/x/BgA-RQ> for more on that).

---

## Serial Example (SLURM script & Source Code)

**DOWNLOAD LINK:** <https://umbc-research.github.io/wiki-code/Quick_Run/run-complexProgram.slurm>

**DOWNLOAD LINK:** <https://umbc-research.github.io/wiki-code/Quick_Run/complexProgram.cpp>

---

## Parallel Example (SLURM script & Source Code)

**DOWNLOAD LINK:** <https://umbc-research.github.io/wiki-code/Quick_Run/run-MPIcomplexProgram.slurm>

**DOWNLOAD LINK:** <https://umbc-research.github.io/wiki-code/Quick_Run/MPIcomplexProgram.cpp>

---

# Compile and Run in Interactive Session

Let us begin by starting an interactive session with the following command:

```java
  srun --cluster=chip-cpu --account=pi_userid --partition=2021 --qos=normal --time=1:00:00 --mem=5000 --pty $SHELL
```

Once you have started your interactive seeion load the Intel 2024a compiler and MPI software:

```java
module load intel/2024a
```

You can check the modules you have loaded with “module list”:

```java
[userid@c21-17 Quick_Run]$ module list                                                                         
                                                                                                                 
Currently Loaded Modules:                                                                                        
  1) slurm/chip-gpu/23.11.4   6) zlib/1.3.1-GCCcore-13.3.0      11) impi/2021.13.0-intel-compilers-2024.2.0      
  2) git/2.33.1               7) binutils/2.42-GCCcore-13.3.0   12) imkl/2024.2.0
  3) shared                   8) intel-compilers/2024.2.0       13) iimpi/2024a
  4) DefaultModules           9) numactl/2.0.18-GCCcore-13.3.0  14) imkl-FFTW/2024.2.0-iimpi-2024a
  5) GCCcore/13.3.0          10) UCX/1.16.0-GCCcore-13.3.0      15) intel/2024a
```

As you can see, loading the intel2024a compiler adds it to our module list and associated MPI software.

## Compile Programs

We compile both programs using the command below. Notice how we use the same *icpx* compiler, but for the MPI version I just add mpi to the start to make it compatible. Besides that, they are essentially the same thing

To compile Non-MPI file:

```java
icpx -O3 -xHost -qmkl=sequential complexProgram.cpp -o complexProgram
```

To compile MPI file:

```java
mpiicpx -O3 -xHost -qmkl=sequential MPIcomplexProgram.cpp -o MPIcomplexProgram
```

## Run Programs

Now you have compiled both programs you can use the follwoing commands to run the programs in your interactive session.

Non-MPI Run Command:

```java
./complexProgram
```

MPI run Command:

```java
./MPIcomplexProgram
```

Output:

```java
[userid@c21-06 Quick_Run]$ ./complexProgram 
Result: 1e+08 (should be ~100000000)
Elapsed time: 2230076685 ns
[userid@c21-06 Quick_Run]$ ./MPIcomplexProgram 
Global sum: 1e+08 (should be ~100000000)
Elapsed time: 2238208222 ns
Number of processes: 1
```

As you can see, this makes sense. We are only using one node, and one process per node for the MPI version, which means no distribution of work (i.e., running in serial). This means the MPI and non-MPI versions will both take about the same time to run.

### Try Using mpirun

Non-MPI Run Command (same as before):

```java
./complexProgram
```

MPI run Command:

```java
mpirun ./MPIcomplexProgram
```

Output:

```java
[userid@c21-06 Quick_Run]$ ./complexProgram 
Result: 1e+08 (should be ~100000000)
Elapsed time: 2228666218 ns
[userid@c21-06 Quick_Run]$ mpirun ./MPIcomplexProgram 
Global sum: 1e+08 (should be ~100000000)
Elapsed time: 2230807479 ns
Number of processes: 1
```

As you can see, the MPI version still runs in essentially the same time, for the same reason as earlier: it is only using one node, and one processor per node, meaning the speed should be essentially the same as *complexProgram*.

# Run with SLURM Script

### Run MPI with Multiple Nodes

In theory, you can do this in the command line, but it is a bit complicated. An easier way to do this is just to use a SLURM script to run the job with the “sbatch” command. You can do this from inside the interactive session above, or directly from the login node.

For comparison, we will also use a slurm file for the non-mpi complex program.

To run with sbatch:

```java
sbatch run-complexProgram.slurm
```

```java
sbatch run-MPIcomplexProgram.slurm
```

Now, to read the outputs use the following:

```java
cat outputcomplexProgram.out
```

```java
cat outputMPIcomplexProgram.out
```

This gives:

```java
[userid@chip Quick_Run]$ sbatch complexProgram.slurm
Submitted batch job 331656 on cluster chip-cpu
[userid@chip Quick_Run]$ cat outputcomplexProgram.out 
Result: 1e+08 (should be ~100000000)
Elapsed time: 2228669868 ns
[userid@chip Quick_Run]$ sbatch MPIcomplexProgram.slurm
Submitted batch job 331657 on cluster chip-cpu
[userid@chip Quick_Run]$ cat outputMPIcomplexProgram.out 
Global sum: 1e+08 (should be ~100000000)
Elapsed time: 1114084667 ns
Number of processes: 2
```

This is great news, and it makes a lot of sense. *MPIcomplexProgram* (2 nodes, 1 process per node) ran in around half the time as complexProgram (1 node, 1 process per node). This makes sense, the workload was divided by 2 for the MPI program.

### Dividing the Workload Further

Using a text editor (e.g., Vim or Nano; see <https://umbc.atlassian.net/wiki/x/JQCBTw>) we will now edit “MPIcomplexProgram.slurm” to further split the workload by chaging the "#SBATCH --ntasks-per-node=1 # MPI processes per node" line to:

```java
#SBATCH --ntasks-per-node=2 # MPI processes per node
```

This now means we are running MPIcomplexProgram on 2 nodes and 2 processors, with in theory will divide the workload by 4, therefore increasing the speed 4×.

After saving your chnages run the file again and check the output:

```java
sbatch MPIcomplexProgram.slurm
```

```java
cat outputMPIcomplexProgram.out
```

This gives:

```java
[userid@chip Quick_Run]$ cat outputMPIcomplexProgram.out 
Global sum: 1e+08 (should be ~100000000)
Elapsed time: 557297203 ns
Number of processes: 4
```

As you can see, with 2 nodes and 2 processors per node, we get an approximately 4× speed increase from the original 2,602,369,382 nanoseconds runtime. ( 2,230,807,479 / 557,297,203 nanoseconds = 4.00)

Now, lets not get ahead of ourselves here. Parallelism is a bit more complicated than just increasing the amount of nodes, and processes per node infinitely, until we reach a runtime of 1 nanosecond. There is an overhead time inherent whenever we need to have separate nodes and processes communicating with each other. For instance, in the following example run the number of nodes was set to 12, and the number of processes per node to 48, we only get a 115× speedup (2,230,807,479 / 19,431,713 = 114.80) instead of a theoretical 576× speedup.

```java
[userid@chip Quick_Run]$ cat outputMPIcomplexProgram.out 
Global sum: 1e+08 (should be ~100000000)
Elapsed time: 19431713 ns
Number of processes: 576
```

As you can see, if you increase the amount of nodes and processes per node too much, you will eventually get negligible benefits. Addtionally, the more resources you ask for the longer your wait times in the cluster queue before your job is executed so think carefully and test to get the right balance.
