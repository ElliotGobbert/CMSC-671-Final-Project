---
page_id: "1033863206"
title: "pyVenv virtual environments"
breadcrumb: "UMBC HPCF - chip > Available Software and Packages on chip (Not University-wide) > Using Python on chip > Virtual Environments > pyVenv virtual environments"
updated_at: "2025-04-10T19:10:04.312Z"
version: 3
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1033863206/pyVenv+virtual+environments"
---

# pyVenv virtual environments

### **How do I create a Python Virtual Environment?**

It is highly recommended that the creation of a Python virtual environment (venv) is done from a slurm allocation, as creating a virtual environment from the login node can create high load, disrupting other users, and (for repeated offenses) resulting in a lock on your account. In addition, there are some reasons to make sure that your build is using the most accurate architecture.

To do this, start by creating an interactive job, as described [here](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033142321/Slurm).

For this example we’ll be installing the package NumPy. But as an example, here’s what the output of a package looks like when trying to import a module that has not been installed:

```java
[mb17@g24-03 ~]$ python -c "import numpy"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

Once in the shell, you should move to your research directory, and load the module associated with the version of python you prefer.

```java
[mb17@g24-03 ~]$ doit_user
[mb17@g24-03 mb17]$ module spider python
-------------------------------------------------------------------------------------------
  IPython: IPython/8.17.2-GCCcore-13.2.0
-------------------------------------------------------------------------------------------
    Description:
      IPython provides a rich architecture for interactive computing with: Powerful
      interactive shells (terminal and Qt-based). A browser-based notebook with support
      for code, text, mathematical expressions, inline plots and other rich media. Support
      for interactive data visualization and use of GUI toolkits. Flexible, embeddable
      interpreters to load into your own projects. Easy to use, high performance tools for
      parallel computing.

    This module can be loaded directly: module load IPython/8.17.2-GCCcore-13.2.0
    Help:
      Description
      ===========
      IPython provides a rich architecture for interactive computing with:
       Powerful interactive shells (terminal and Qt-based).
       A browser-based notebook with support for code, text, mathematical expressions, inline plots and other rich media.
       Support for interactive data visualization and use of GUI toolkits.
       Flexible, embeddable interpreters to load into your own projects.
       Easy to use, high performance tools for parallel computing.

      More information
      ================
Homepage: https://ipython.org/index.html
      
      Included extensions
      ===================
      asttokens-2.4.1, backcall-0.2.0, executing-2.0.1, ipython-8.17.2, matplotlib-
      inline-0.1.6, pickleshare-0.7.5, prompt_toolkit-3.0.41, pure_eval-0.2.2,
      stack_data-0.6.3, traitlets-5.13.0

-------------------------------------------------------------------------------------------
  Python:
-------------------------------------------------------------------------------------------
    Description:
      Python is a programming language that lets you work more quickly and integrate your
      systems more effectively.
     Versions:
        Python/2.7.18-GCCcore-12.3.0
        Python/3.10.4-GCCcore-11.3.0-bare
        Python/3.10.8-GCCcore-12.2.0-bare
        Python/3.10.8-GCCcore-12.2.0
        Python/3.11.3-GCCcore-12.3.0
        Python/3.11.5-GCCcore-13.2.0
        Python/3.12.3-GCCcore-13.3.0
-------------------------------------------------------------------------------------------
  For detailed information about a specific "Python" package (including how to load the modules
...

[mb17@g24-03 mb17]$ module load Python/3.12.3-GCCcore-13.3.0
[mb17@g24-03 mb17]$ 
```

At this point, you can make your python virtual environment as normal:

```java
[mb17@g24-03 mb17]$ python -m venv ./exampleEnvironment
[mb17@g24-03 mb17]$ source ./exampleEnvironment/bin/activate
(exampleEnvironment) [mb17@g24-03 mb17]$
```

Now that you’ve created your environment, you can use pip to install various packages:

```java
(exampleEnvironment) [mb17@g24-03 mb17]$ pip install numpy
Collecting numpy
  Downloading numpy-2.2.3-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (62 kB)
     ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 62.0/62.0 kB 3.0 MB/s eta 0:00:00
Downloading numpy-2.2.3-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (16.1 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 16.1/16.1 MB 75.1 MB/s eta 0:00:00
Installing collected packages: numpy
Successfully installed numpy-2.2.3
[notice] A new release of pip is available: 24.0 -> 25.0.1
[notice] To update, run: pip install --upgrade pip
(exampleEnvironment) [mb17@g24-03 mb17]$ python -c "import numpy"
```

When you’re finished, you can deactivate your environment by running the following:

```java
(exampleEnvironment) [mb17@g24-03 mb17]$ deactivate
[mb17@g24-03 mb17]$
```

Alternatively, you do not have to use an interactive job, but can instead use sbatch to submit a script for slurm to execute automatically.

Using your favorite text editor, create a new slurm file.

Here is an example file that I used to create a virtual environment:

```java
#!/bin/bash
#------------------------------------------
#SBATCH --job-name newEnvironment
#SBATCH --cluster=chip-cpu
#SBATCH --output=newEnvironment%j.out
#SBATCH --error=newEnvironment%j.err
#SBATCH --time=1:00:00
#SBATCH --mem=5000
#SBATCH --account=pi_doit
#SBATCH --partition=2021
#SBATCH --qos=normal
#Note that by default both standard output and standard error are directed to a file of the name "slurm-%j.out", 
#where the "%j" is replaced with the job allocation number. The file will be generated on the first node of the job allocation. 
#Other than the batch script itself, Slurm does no movement of user files.

module load Python/3.12.3-GCCcore-13.3.0

python -m venv ./exampleEnvironment2

source ./exampleEnvironment2/bin/activate

pip install numpy
python -c "import numpy"
```

Once we finish writing/saving this file, we can submit is using sbatch:

```java
[mb17@chip examples]$ ls
createEnvironment.slurm
[mb17@chip examples]$ sbatch createEnvironment.slurm
Submitted batch job 2170 on cluster chip-cpu
[mb17@chip examples]$ ls
createEnvironment.slurm  exampleEnvironment2  newEnvironment2170.err  newEnvironment2170.out
```

If you check the output of the file newEnvironment2170.out (note yours will be called newEnvironment followed by the job number you just submitted), we can see the following:

```java
[mb17@chip examples]$ cat newEnvironment2170.out
Collecting numpy
  Using cached numpy-2.2.3-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (62 kB)
Using cached numpy-2.2.3-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (16.1 MB)
Installing collected packages: numpy
Successfully installed numpy-2.2.3
[mb17@chip examples]$
```

We see a successful installation. Additionally, if we look at the newEnvironment2170.err file:

```java
[mb17@chip examples]$ cat newEnvironment2170.err

[notice] A new release of pip is available: 24.0 -> 25.0.1
[notice] To update, run: pip install --upgrade pip
```

We see no errors showing a failed import from the python import statement we wrote in the slurm batch file.
