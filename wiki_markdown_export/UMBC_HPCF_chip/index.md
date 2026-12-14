---
page_id: "1082589207"
title: "UMBC HPCF - chip"
breadcrumb: "UMBC HPCF - chip"
updated_at: "2026-12-11T20:15:36.698Z"
version: 102
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1082589207/UMBC+HPCF+-+chip"
---

# UMBC HPCF - chip

## Overview

The UMBC HPCF(High Performance Computing Facility) is composed of a single cluster, named `chip`.

Any UMBC staff, faculty, or student may request an account on the cluster to access cluster resources. Accounts must each belong to one or more cluster groups. Cluster groups may only be requested by faculty or staff. Groups are created for research groups, grant awards, or classes.

All of the machines (or computers) composing the cluster are called “cluster nodes”. The “compute nodes” are those intended for computationally intensive tasks. In contrast, the “login nodes” (a.k.a., edge nodes or user nodes) are not meant for intense processing and are only intended for file editing, navigating the file system and storage, and kicking-off slurm jobs. Attempting to run load-generating tasks on the login node can cause a noticeable slow down for other users. These tasks will be killed by system administrators. Repeated offenses may result in a lock of your cluster account. Instead, computationally intensive tasks should be run via Slurm, the cluster workload manager.

![chip.png](https://umbc.atlassian.net/wiki/download/attachments/1082589207/chip.png?api=v2)

---

## [Tutorials](https://umbc.atlassian.net/wiki/spaces/faq/pages/1239908360/Tutorials)

Walk-throughs of common tasks on chip, leveraging our UMBC-Research GitHub

**Welcome to the chip cluster**

These tutorials are designed to get new users on chip comfortable with the environment and common tasks.

- [Getting Started on Chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1112506439/Getting+Started+on+chip)
- [Quick Run Guide](https://umbc.atlassian.net/wiki/x/AQCKV)

**Common Questions**

- [How to Edit Code on Chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1333854245/How+to+Edit+Code+on+chip)
- [How to Compile on Chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1284276235/How+to+Compile+on+chip)
- [How to Run on Chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1325957222/How+to+Run+on+chip)

# **HPCF Documentation**

### **(Individual pages on specific topics)**

## [Connecting](https://umbc.atlassian.net/wiki/spaces/faq/pages/1219461147/Connecting+to+chip+HPC)

Information on how to connect and access the chip cluster.

**Helpful Pages**

- [Terminal Emulators](https://umbc.atlassian.net/wiki/spaces/faq/pages/1219461147/Connecting+to+chip+HPC#Terminal-Emulators)
- [Credentials](https://umbc.atlassian.net/wiki/spaces/faq/pages/1219461147/Connecting+to+chip+HPC#Credentials)
- [MFA (Multi-Factor Authentication)](https://umbc.atlassian.net/wiki/spaces/faq/pages/1219461147/Connecting+to+chip+HPC#Multi-Factor-Authentication) (VPN & Duo)
- [File transfers](https://umbc.atlassian.net/wiki/spaces/faq/pages/1161756678/File+Transfer+To+and+From+chip)
- [Accessing GUI Applications on Chip using X11 Forwarding](https://umbc.atlassian.net/wiki/spaces/faq/pages/1202749443/Accessing+GUI+Applications+on+Chip+Using+X11+Forwarding)
- [Removing Users from Chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1357283329/Removing+Users+from+Chip)

**Common Questions**

- [How To Create a Chip Account](https://umbc.atlassian.net/wiki/spaces/faq/pages/1112506439/Getting+Started+on+chip#Requesting-a-User-Account-on-chip)
- [How to Connect to Chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1112506439/Getting+Started+on+chip#Accessing-chip)
- [How to Access Research Volumes](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072267344/Storage#Accessing-Research-Volumes)

## [Storage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072267344/Storage)

Information on accessing and using home directories, research storage, permissions, etc

**Helpful Pages**

- [Home directories](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072267344/Storage#Home-Directories)
- [Research Volumes](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072267344/Storage#HPCF-Research-Volumes)
- [Available Space](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072267344/Storage#How-Much-Space-Is-Left%3F)
- [umask Settings](https://umbc.atlassian.net/wiki/spaces/faq/pages/1239744625/umask+Setting)
- [Permissions for files/directories](https://umbc.atlassian.net/wiki/spaces/faq/pages/1239810081/Permissions+for+files+directories)
- [Posture on Sensitive Data](https://umbc.atlassian.net/wiki/spaces/faq/pages/1268350978/Posture+on+Sensitive+Data)
- [Scratch Space](https://umbc.atlassian.net/wiki/spaces/faq/pages/1285718125/Scratch+Space+Temporary+Storage+Directory)

**Common Questions**

- [How to check home directory usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1104609306/How+to+check+home+directory+usage+on+chip)
- [What to do if you run out of space in your home directory](https://umbc.atlassian.net/wiki/spaces/faq/pages/1118765095/What+to+do+if+I+run+out+of+space+in+my+chip+home+directory)

## [Cluster Specifications](https://umbc.atlassian.net/wiki/spaces/faq/pages/1289486353/Cluster+Specifications)

Information about the cluster and its components.

**Helpful Pages**

- [CPU and GPU Specifications](https://umbc.atlassian.net/wiki/spaces/faq/pages/1289486353/Cluster+Specifications)
- [chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage)
- [Node Schematics](https://umbc.atlassian.net/wiki/spaces/faq/pages/1333821495/Node+Schematics)
- [Operating System](https://umbc.atlassian.net/wiki/spaces/faq/pages/edit-v2/1289486353#Operating-System)
- [Network Connections](https://umbc.atlassian.net/wiki/spaces/faq/pages/edit-v2/1289486353#Networking-Connections)
- [Available Storage Space](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072267344/Storage#How-Much-Space-Is-Left%3F)

**Common Questions**

- [How we deal with sensitive data](https://umbc.atlassian.net/wiki/spaces/faq/pages/1268350978/Posture+on+Sensitive+Data)
- [How to be Removed from Chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1357283329/Removing+Users+from+Chip)

---

## [Editing Code](https://umbc.atlassian.net/wiki/spaces/faq/pages/1218871343/Editing+Code)

Information on using various code editors such as emacs, nano, vim, vscode, etc

**Helpful Pages**

- [Emacs](https://www.gnu.org/software/emacs/)
- [Nano](https://www.nano-editor.org/)
- [Vim](https://www.vim.org/)
- VSCode
- Bash commands

**Common Questions**

- [How to Edit Code on Chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1333854245/How+to+Edit+Code+on+chip)

## [Slurm](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033142321/Slurm)

Information on submitting, monitoring, and running jobs on the cluster.

**Helpful Pages**

- [Basic Slurm Commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1335951387/Basic+Slurm+Commands)
- [chip Partitions and Usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1249509377/chip+Partitions+and+Usage)
- [Chip Slurm usage rules](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033142321/Slurm#Chip-Slurm-Usage-Rules)
- [How do I request GPU memory?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1321664513/How+do+I+request+GPU+memory)
- [Common Slurm Errors](https://umbc.atlassian.net/wiki/spaces/faq/pages/1354399761/Common+Slurm+Errors)

**Common Questions**

- [What is Slurm?](https://umbc.atlassian.net/wiki/spaces/faq/pages/edit-v2/1033142321#What-is-Slurm%3F)
- [How to run an interactive job](https://umbc.atlassian.net/wiki/spaces/faq/pages/1134264329/How+do+I+run+an+interactive+job)

## [Available Software and Packages](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032880207/Available+Software+and+Packages+on+chip+Not+University-wide)

Information on using Python virtual environments, module systems, etc

**Helpful Pages**

- [Modules](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032880207/Available+Software+and+Packages+on+chip+Not+University-wide#Modules)
- [Python Virtual Environments](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032880207/Available+Software+and+Packages+on+chip+Not+University-wide#Python-Virtual-Environments)
- [List of All Modules](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032880207/Available+Software+and+Packages+on+chip+Not+University-wide#All-User-Modules-Grouped-By-Functionality:)

**Common Questions**

- [How to use modules](https://umbc.atlassian.net/wiki/spaces/faq/pages/1330053125/How+to+use+modules)
- [How to use Python on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033535508/Using+Python+on+chip)
- [How to run a Jupyter notebook on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1104805915/How+do+I+run+a+new+jupyter+notebook+on+chip)
- [How do I use multiple GPUs in a Jupyter Notebook?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1339654153/How+do+I+use+multiple+GPUs+in+a+Jupyter+Notebook)
