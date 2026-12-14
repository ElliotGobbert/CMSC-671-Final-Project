---
page_id: "1150156801"
title: "mpi4py Installation"
breadcrumb: "UMBC HPCF - chip > Available Software and Packages on chip (Not University-wide) > Using Python on chip > mpi4py Installation"
updated_at: "2025-04-21T15:22:37.117Z"
version: 1
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1150156801/mpi4py+Installation"
---

# mpi4py Installation

Users trying to run mpi4py may need some extra steps to install.

First, there is a documented issue with mpi4py on versions of python 3.9+ on clusters, so using conda is recommended instead.

Second, you’ll need to make sure a version of MPI is loaded.

Finally, install into the conda environment using conda.

The whole process should look something like the below:

```java
[mb17@chip ~]$ srun --cluster=chip-gpu --time=1000 --mem=500 --gres=gpu:1 --account=pi_doit --pty $SHELL
srun: job 51193 queued and waiting for resources
srun: job 51193 has been allocated resources
[mb17@g24-05 ~]$ clear
[mb17@g24-05 ~]$
exit
[mb17@chip ~]$ clear
[mb17@chip ~]$ srun --cluster=chip-gpu --time=1000 --mem=500 --gres=gpu:1 --account=pi_doit --pty $SHELL
srun: job 51194 queued and waiting for resources
srun: job 51194 has been allocated resources
[mb17@g24-05 ~]$ module load Anaconda3
[mb17@g24-05 ~]$ module keyword openmpi
-------------------------------------------------------------------------------------------------------------------------------------------

The following modules match your search criteria: "openmpi"
-------------------------------------------------------------------------------------------------------------------------------------------

  OpenMPI: OpenMPI/4.1.1-GCC-10.3.0, OpenMPI/4.1.4-GCC-11.3.0, OpenMPI/4.1.5-GCC-12.3.0, OpenMPI/4.1.6-GCC-13.2.0
    The Open MPI Project is an open source MPI-3 implementation.

  blacs/openmpi/gcc/64: blacs/openmpi/gcc/64/1.1patch03

  fftw3/openmpi/gcc/64: fftw3/openmpi/gcc/64/3.3.10

  globalarrays/openmpi/gcc/64: globalarrays/openmpi/gcc/64/5.8

  gompi: gompi/2021a, gompi/2022a, gompi/2023a, gompi/2023b
    GNU Compiler Collection (GCC) based compiler toolchain, including OpenMPI for MPI support.

  openmpi/gcc/64: openmpi/gcc/64/4.1.5

  openmpi/mlnx/gcc/64: openmpi/mlnx/gcc/64/4.1.5a1

  openmpi4/gcc: openmpi4/gcc/4.1.5

-------------------------------------------------------------------------------------------------------------------------------------------

To learn more about a package execute:

   $ module spider Foo

where "Foo" is the name of a module.

[mb17@g24-05 ~]$ module load OpenMPI/4.1.6-GCC-13.2.0
#As you can see I chose this specific version of MPI, but use what works for your code
[mb17@g24-05 ~]$ conda create -n openMPI_Test
#Name it whatever you like
Channels:
 - defaults
Platform: linux-64
Collecting package metadata (repodata.json): done
Solving environment: done

## Package Plan ##

  environment location: /umbc/rs/doit/users/mb17/conda_envs/openMPI_Test

Proceed ([y]/n)? y

Preparing transaction: done
Verifying transaction: done
Executing transaction: done
#
# To activate this environment, use
#
#     $ conda activate openMPI_Test
#
# To deactivate an active environment, use
#
#     $ conda deactivate
(openMPI_Test)[mb17@g24-05 ~]$ echo $MPICC
#verify that MPICC is an enviroment variable

(openMPI_Test)[mb17@g24-05 ~]$ export MPICC=$(which mpicc)
(openMPI_Test)[mb17@g24-05 ~]$ echo $MPICC
/usr/ebuild/installs/software/OpenMPI/4.1.6-GCC-13.2.0/bin/mpicc
(openMPI_Test)[mb17@g24-05 ~]$ conda install mpi4py
Channels:
 - defaults
Platform: linux-64
Collecting package metadata (repodata.json): done
Solving environment: done
...
Proceed ([y]/n)? y

Downloading and Extracting Packages:

Preparing transaction: done
Verifying transaction: done
Executing transaction: done

#we can now verify that mpi4py installed
(openMPI_Test)[mb17@g24-05 ~]$ python -c "from mpi4py import MPI"
[g24-05:1371048] OPAL ERROR: Not initialized in file pmix3x_client.c at line 112
--------------------------------------------------------------------------
The application appears to have been direct launched using "srun",
but OMPI was not built with SLURM's PMI support and therefore cannot
execute. There are several options for building PMI support under
SLURM, depending upon the SLURM version you are using:

  version 16.05 or later: you can use SLURM's PMIx support. This
  requires that you configure and build SLURM --with-pmix.

  Versions earlier than 16.05: you must use either SLURM's PMI-1 or
  PMI-2 support. SLURM builds PMI-1 by default, or you can manually
  install PMI-2. You must then build Open MPI using --with-pmi pointing
  to the SLURM PMI library location.

Please configure as appropriate and try again.
--------------------------------------------------------------------------
*** An error occurred in MPI_Init_thread
*** on a NULL communicator
*** MPI_ERRORS_ARE_FATAL (processes in this communicator will now abort,
***    and potentially your MPI job)
[g24-05:1371048] Local abort before MPI_INIT completed completed successfully, but am not able to aggregate error messages, and not able to guarantee that all other processes were killed!

#This error is ok! It's basically saying that mpi4py can't be run on an srun interactive session, and should be used via sbatch. This confirms mpi4py installed successfully!
(openMPI_Test)[mb17@g24-05 ~]$
```
