---
page_id: "1382088721"
title: "Gaussian 16"
breadcrumb: "UMBC HPCF - chip > Available Software and Packages on chip (Not University-wide) > Gaussian 16"
updated_at: "2025-08-01T16:52:14.245Z"
version: 4
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1382088721/Gaussian+16"
---

# Gaussian 16

**Table of Contents**

- [What is Gaussian?](#Gaussian16-WhatisGaussian?)
- [Access Requirements](#Gaussian16-AccessRequirements)
- [Getting Started with Gaussian](#Gaussian16-GettingStartedwithGaussian)
  - [Loading the Gaussian Module](#Gaussian16-LoadingtheGaussianModule)
  - [Running Gaussian Jobs](#Gaussian16-RunningGaussianJobs)
    - [Example: Single-Point Energy Calculation](#Gaussian16-Example:Single-PointEnergyCalculation)
      - [Gaussian Job Files Sections:](#Gaussian16-GaussianJobFilesSections:)
      - [Executing Gaussian Job File](#Gaussian16-ExecutingGaussianJobFile)

# What is Gaussian?

For more information, refer to the website for [Gaussian 16](https://gaussian.com/gaussian16/)

Gaussian 16 is the latest version of the Gaussian series of electronic structure programs, used by chemists, chemical engineers, biochemists, physicists and other scientists worldwide. Gaussian 16 provides a wide-ranging suite of the most advanced modeling capabilities available. You can use it to investigate the real-world chemical problems that interest you, in all of their complexity, even on modest computer hardware.

# Access Requirements

Due to Gaussian’s licensing requirements, access to the software must be restricted through group permissions. To use Gaussian, you must be a member of the `gaussian` group.

To create a request to be added to the `gaussian` group, go to <http://hpcf.umbc.edu> and navigate to the “User Support” dropdown, and select “Requesting Help”.

[Request Gaussian Access Here](https://rtforms.umbc.edu/rt_authenticated/doit/DoIT-support.php?auto=Research%20Computing)

Once logged in:

- In the section marked “Research Computing Action:”, click the dropdown and select “High Performance Computing”
- In the section marked “HPC Action:”, click the dropdown and select “User Account Creation/Modification”
- In the section marked “Existing PI Email:”, enter your PI’s UMBC email (this is the group owner).
- In the section marked “Existing Group Name:”, enter your PI group name (this is pi\_$GROUP, where $GROUP is your PI’s UMBC username).
- In the section marked “Project Title”, enter the title of the project that you will be using Gaussian for.
- In the section marked “Project Abstract”, enter the abstract of the project you will be using Gaussian for.
- In the section marked “Notes/Comments:”, enter the details of your request, including some details how you are planning to use Gaussian in your research. For example, something such as:

```java
I require access to Gaussian, can you add me, $USER, to the gaussian group? I require access to Gaussian to... *insert intended use case*. Thank you!
```

Once you have put in this request, your ticket will be sent to DoIT staff, where they will review your request and add your user account to the `gaussian` group!

# Getting Started with Gaussian

For specific information on Gaussian, please refer to the [Gaussian man page](https://gaussian.com/man/)

This section provides some simple examples on how to begin using Gaussian for your research on chip!

### Loading the Gaussian Module

Inside your sbatch file or inside an interactive srun job, you must load the Gaussian module.

For information on how to Slurm jobs, see: [How to Run on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1325957222/How+to+Run+on+chip)

```java
module load Gaussian/16.A.03-AVX2
```

### Running Gaussian Jobs

Gaussian jobs are ran by submitting a Gaussian Job File (.gjf), which is an input file for Gaussian that specifies all details needed to perform the computational chemistry calculation. Gaussian Job Files must contain specific sections defining the attributes and parameters of your job.

#### Example: Single-Point Energy Calculation

The following Gaussian Job File, `water_sp.gjf`, is a single point energy calculation for a water molecule.

```java
# water_sp.gjf
%mem=4GB
%nprocshared=4
# HF/6-31G(d) SP

Water single point energy

0 1
O     0.000000    0.000000    0.117790
H     0.000000    0.761561   -0.471161
H     0.000000   -0.761561   -0.471161
```

##### Gaussian Job Files Sections:

- 1. Resource Specifications - where you define what computational resources to use for the job

  - In the above file, these are the following lines:
  - `%mem=4GB` - Defining the amount of memory to use
  - `%nprocshared=4` - Defining the number of CPU cores to use
- 2. Calculation Method Line - where you define the calculations to be performed

  - `HF/6-31G(d) SP` - This contains the info about the calculations

    - `HF`: Specifies the Hartree-Fock method, which is a quantum mechanical ab initio method that determines molecular electronic structure
    - `6-31G(d)`: Defines the basis set (a mathematical representation of molecular orbitals) to use; this is a split-valence basis set with polarization functions on heavy atoms
    - `SP`: Stands for "Single Point" calculation, meaning it computes the energy at the specified geometry without optimizing the structure
- 3. Title Section - a descriptive title for your calculation

  - `Water single point energy` - Title for calculation
- 4. Molecular Specification

  - ```java
    0 1
    O     0.000000    0.000000    0.117790
    H     0.000000    0.761561   -0.471161
    H     0.000000   -0.761561   -0.471161
    ```
  - Molecular specification for water molecule
- 5. Blank Line

  - Gaussian Job Files must end with a blank line for Gaussian to properly read the input
  - If your file is missing this, you may receive an error similar to
  - ```java
    Error: segmentation violation
       rax 0x0000000000000000, rbx 0x0000000010df02d8, rcx 0x0000155554e3e96b
       rdx 0x0000000000000000, rsp 0x00007fffffff56a8, rbp 0x0000000002f1a390
       rsi 0x000000000000000b, rdi 0x00000000003492ae, r8  0x0000155454dff000
       r9  0x00007fffffff4e84, r10 0x0000155554e12ea8, r11 0x0000000000000202
       r12 0x00007fffffff5760, r13 0x00007fffffff57d8, r14 0x00007fffffff57d0
       r15 0x0000000010df02f8
      /lib64/libc.so.6(+0x3e730) [0x155554e3e730]
      /lib64/libc.so.6(kill+0xb) [0x155554e3e96b]
    ```

##### Executing Gaussian Job File

To run the Gaussian Job File, use the `g16` command:

```java
g16 water_sp.gjf
```

This command will now run, and eventually complete. It will create a log file, named `water_sp.log`, that contains the results of the job execution. If your job ran successfully, you will see a line towards the bottom of the file stating:

```java
Normal termination of Gaussian 16 at Fri Aug  1 12:08:31 2025.
```
