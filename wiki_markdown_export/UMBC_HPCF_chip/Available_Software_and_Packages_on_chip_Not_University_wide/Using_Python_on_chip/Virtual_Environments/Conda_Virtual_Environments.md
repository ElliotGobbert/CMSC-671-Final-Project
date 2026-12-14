---
page_id: "1032814637"
title: "Conda Virtual Environments"
breadcrumb: "UMBC HPCF - chip > Available Software and Packages on chip (Not University-wide) > Using Python on chip > Virtual Environments > Conda Virtual Environments"
updated_at: "2025-12-05T19:27:56.014Z"
version: 14
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1032814637/Conda+Virtual+Environments"
---

# Conda Virtual Environments

### On this page:

[Conda on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032814637/Conda+Virtual+Environments#Conda-on-chip)

[First-Time Setup: Loading and Configuring Conda](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032814637/Conda+Virtual+Environments#First-Time-Setup%3A-Loading-and-Configuring-Conda)

[Creating a Virtual Environment](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032814637/Conda+Virtual+Environments#Creating-a-New-Conda-Environment)

[Using conda with slurm/sbatch](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032814637/Conda+Virtual+Environments#Using-conda-with-slurm%2Fsbatch)

---

## **Conda on** `chip`

Anaconda is a 3rd party package manager, similar to `pip` and `venv`, that is used to create and manage isolated software environments. To use anaconda, you’ll need to make sure that both the conda module is loaded, and initialized. This guide will help you set up and use Anaconda (Conda) environments on the CHIP cluster.

## **First-Time Setup: Loading and Configuring Conda**

1. **Start by creating an interactive job**, as described [here](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033142321/Slurm).

Important Recommendation: **Always create Conda environments from within a Slurm allocation.** Creating environments on the login node can cause high system load, disrupt other users, and (for repeated offenses) resulting in a lock on your account. In addition, there are some reasons to make sure that your build is using the most accurate architecture.

For this example, we’ll be installing the package NumPy. But as an example, here’s what the output of a package looks like when trying to import a module that has not been installed:

```java
[user@g24-03 ~]$ python -c "import numpy"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

2. **Load the Conda module:**

Once in the shell, you should move to your research directory, and load the Anaconda module version you prefer.

```java
[user@g24-03 examples]$ module spider anaconda

-------------------------------------------------------------------------------------------
  Anaconda2: Anaconda2/2019.10
-------------------------------------------------------------------------------------------
    Description:
      Built to complement the rich, open source Python community, the Anaconda platform
      provides an enterprise-ready data analytics platform that empowers companies to
      adopt a modern open data science analytics architecture.

    This module can be loaded directly: module load Anaconda2/2019.10

    Help:

      Description
      ===========
      Built to complement the rich, open source Python community,
      the Anaconda platform provides an enterprise-ready data analytics platform
      that empowers companies to adopt a modern open data science analytics architecture.

      More information
      ================
       - Homepage: https://www.anaconda.com

-------------------------------------------------------------------------------------------
  Anaconda3: Anaconda3/2024.02-1
-------------------------------------------------------------------------------------------
    Description:
      Built to complement the rich, open source Python community, the Anaconda platform
      provides an enterprise-ready data analytics platform that empowers companies to
      adopt a modern open data science analytics architecture.

    This module can be loaded directly: module load Anaconda3/2024.02-1

    Help:

      Description
      ===========
      Built to complement the rich, open source Python community,
      the Anaconda platform provides an enterprise-ready data analytics platform
      that empowers companies to adopt a modern open data science analytics architecture.
[user@g24-03 examples]$ module load Anaconda3/2024.02-1
```

3. **Initialize Conda for your shell:**

Now that we’ve loaded the Anaconda module, we can use conda you normally might. Start by initializing conda:

```java
[user@g24-03 ~]$ conda init
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/condabin/conda
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/bin/conda
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/bin/conda-env
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/bin/activate
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/bin/deactivate
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/etc/profile.d/conda.sh
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/etc/fish/conf.d/conda.fish
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/shell/condabin/Conda.psm1
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/shell/condabin/conda-hook.ps1
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/lib/python3.11/site-packages/xontrib/conda.xsh
no change     /usr/ebuild/installs/software/Anaconda3/2024.02-1/etc/profile.d/conda.csh
modified      /home/user/.bashrc

==> For changes to take effect, close and re-open your current shell. <==
[user@g24-03 ~]$
```

**Log out and log back in for the changes to take effect.** Exit the slurm allocation, and re-run the slurm job, and reload the Anaconda module.

4. **System configuration**

A system level `.condarc` has been put in place that will put all environments into the directory:`/umbc/rs/${primaryGroupName}/users/${USER}/conda_envs/`. When activating the environment, it will by default activate it, and display the full path to the environment. This can be changed by creating/modifying a user level .condarc (in your home directory). The command `conda config --set env_prompt '({name})'` will automatically create and modify this file with the appropriate setting.

## **Creating a New Conda Environment**

Create a new environment, and now you can install packages.

1. **Create and activate your environment**

```java
(base) [user@g24-03 ~]$ conda create -n testEnvironment
Channels:
 - defaults
Platform: linux-64
Collecting package metadata (repodata.json): done
Solving environment: done

## Package Plan ##

  environment location: /home/user/.conda/envs/testEnvironment

Proceed ([y]/n)? y

Preparing transaction: done
Verifying transaction: done
Executing transaction: done
#
# To activate this environment, use
#
#     $ conda activate testEnvironment
#
# To deactivate an active environment, use
#
#     $ conda deactivate

(base) [user@g24-03 ~]$ conda activate testEnvironment
```

2. **Install packages**

With the environment active, you can now install packages using `conda` or `pip`.

```java
(testEnvironment) [user@g24-03 ~]$ conda install numpy
Channels:
 - defaults
Platform: linux-64
Collecting package metadata (repodata.json): done
Solving environment: done

## Package Plan ##

  environment location: /home/user/.conda/envs/testEnvironment

  added / updated specs:
    - numpy

The following packages will be downloaded:

    package                    |            build
    ---------------------------|-----------------
    bzip2-1.0.8                |       h5eee18b_6         262 KB
    ca-certificates-2025.2.25  |       h06a4308_0         129 KB
    expat-2.6.4                |       h6a678d5_0         180 KB
    ld_impl_linux-64-2.40      |       h12ee557_0         710 KB
    libffi-3.4.4               |       h6a678d5_1         141 KB
    libmpdec-4.0.0             |       h5eee18b_0          86 KB
    mkl-service-2.4.0          |  py313h5eee18b_2          66 KB
    mkl_fft-1.3.11             |  py313h5eee18b_0         207 KB
    mkl_random-1.2.8           |  py313h06d7b56_0         324 KB
    numpy-2.2.2                |  py313hf4aebb8_0          11 KB
    numpy-base-2.2.2           |  py313h3fc9231_0         8.5 MB
    openssl-3.0.16             |       h5eee18b_0         5.2 MB
    pip-25.0                   |  py313h06a4308_0         2.5 MB
    python-3.13.2              |hf623796_100_cp313        36.2 MB
    python_abi-3.13            |          0_cp313           6 KB
    setuptools-72.1.0          |  py313h06a4308_0         2.6 MB
    sqlite-3.45.3              |       h5eee18b_0         1.2 MB
    tk-8.6.14                  |       h39e8969_0         3.4 MB
    tzdata-2025a               |       h04d1e81_0         117 KB
    wheel-0.45.1               |  py313h06a4308_0         144 KB
    xz-5.6.4                   |       h5eee18b_1         567 KB
    zlib-1.2.13                |       h5eee18b_1         111 KB
    ------------------------------------------------------------
                                           Total:        62.7 MB

The following NEW packages will be INSTALLED:

  _libgcc_mutex      pkgs/main/linux-64::_libgcc_mutex-0.1-main
  _openmp_mutex      pkgs/main/linux-64::_openmp_mutex-5.1-1_gnu
  blas               pkgs/main/linux-64::blas-1.0-mkl
  bzip2              pkgs/main/linux-64::bzip2-1.0.8-h5eee18b_6
  ca-certificates    pkgs/main/linux-64::ca-certificates-2025.2.25-h06a4308_0
  expat              pkgs/main/linux-64::expat-2.6.4-h6a678d5_0
  intel-openmp       pkgs/main/linux-64::intel-openmp-2023.1.0-hdb19cb5_46306
  ld_impl_linux-64   pkgs/main/linux-64::ld_impl_linux-64-2.40-h12ee557_0
  libffi             pkgs/main/linux-64::libffi-3.4.4-h6a678d5_1
  libgcc-ng          pkgs/main/linux-64::libgcc-ng-11.2.0-h1234567_1
  libgomp            pkgs/main/linux-64::libgomp-11.2.0-h1234567_1
  libmpdec           pkgs/main/linux-64::libmpdec-4.0.0-h5eee18b_0
  libstdcxx-ng       pkgs/main/linux-64::libstdcxx-ng-11.2.0-h1234567_1
  libuuid            pkgs/main/linux-64::libuuid-1.41.5-h5eee18b_0
  mkl                pkgs/main/linux-64::mkl-2023.1.0-h213fc3f_46344
  mkl-service        pkgs/main/linux-64::mkl-service-2.4.0-py313h5eee18b_2
  mkl_fft            pkgs/main/linux-64::mkl_fft-1.3.11-py313h5eee18b_0
  mkl_random         pkgs/main/linux-64::mkl_random-1.2.8-py313h06d7b56_0
  ncurses            pkgs/main/linux-64::ncurses-6.4-h6a678d5_0
  numpy              pkgs/main/linux-64::numpy-2.2.2-py313hf4aebb8_0
  numpy-base         pkgs/main/linux-64::numpy-base-2.2.2-py313h3fc9231_0
  openssl            pkgs/main/linux-64::openssl-3.0.16-h5eee18b_0
  pip                pkgs/main/linux-64::pip-25.0-py313h06a4308_0
  python             pkgs/main/linux-64::python-3.13.2-hf623796_100_cp313
  python_abi         pkgs/main/linux-64::python_abi-3.13-0_cp313
  readline           pkgs/main/linux-64::readline-8.2-h5eee18b_0
  setuptools         pkgs/main/linux-64::setuptools-72.1.0-py313h06a4308_0
  sqlite             pkgs/main/linux-64::sqlite-3.45.3-h5eee18b_0
  tbb                pkgs/main/linux-64::tbb-2021.8.0-hdb19cb5_0
  tk                 pkgs/main/linux-64::tk-8.6.14-h39e8969_0
  tzdata             pkgs/main/noarch::tzdata-2025a-h04d1e81_0
  wheel              pkgs/main/linux-64::wheel-0.45.1-py313h06a4308_0
  xz                 pkgs/main/linux-64::xz-5.6.4-h5eee18b_1
  zlib               pkgs/main/linux-64::zlib-1.2.13-h5eee18b_1

Proceed ([y]/n)? y

Downloading and Extracting Packages:

Preparing transaction: done
Verifying transaction: done
Executing transaction: done
(testEnvironment) [user@g24-03 ~]$ python -c "import numpy"
(testEnvironment) [user@g24-03 ~]$
```

As you can see, we have now successfully installed numpy into our conda environment.

## Using conda with slurm/sbatch

Sometimes when activating conda environments in non-interactive submissions (ie, scripts, batch jobs, etc), conda can not be properly activated, which can result in issues with conda.

> 'conda activate env'

can sometimes fail if the shell/conda is not initialized properly, which is why the following line can be useful.

Using eval command takes a string as input and then executes it as a shell command, the 'conda shell.bash activate /path...' command is the command being run.

> eval "$(conda shell.bash activate /path/to/your/file)"

Verify Conda prefix is loaded correctly

> echo $CONDA\_PREFIX

**Example:**

```java
#!/bin/bash

#SBATCH --cluster chip-gpu
#SBATCH --job-name test_env
#SBATCH --gres=gpu:1
#SBATCH --output=test_env-%j.out
#SBATCH --error=test_env-%j.err
#SBATCH --time=1:00:00
#SBATCH --mem=5000

module load Anaconda3

# Initialize Conda and activate your environment in one go
eval "$(conda shell.bash activate my_env)"

# Verify that it worked
echo $CONDA_PREFIX
[user@chip ~]$
```

This **single-step approach** uses:

```java
eval "$(conda shell.bash activate /path/to/your/env)"
```
