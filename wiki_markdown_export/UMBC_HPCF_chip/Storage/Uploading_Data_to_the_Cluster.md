---
page_id: "1576534018"
title: "Uploading Data to the Cluster"
breadcrumb: "UMBC HPCF - chip > Storage > Uploading Data to the Cluster"
updated_at: "2025-12-17T19:30:43.743Z"
version: 3
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1576534018/Uploading+Data+to+the+Cluster"
---

# Uploading Data to the Cluster

- [Upload Using the scp command](#UploadingDatatotheCluster-UploadUsingthescpcommand)
  - [Prerequisites](#UploadingDatatotheCluster-Prerequisites)
  - [Step-by-Step Instructions](#UploadingDatatotheCluster-Step-by-StepInstructions)
    - [1. Open a Terminal](#UploadingDatatotheCluster-1.OpenaTerminal)
    - [2. Basic scp Syntax](#UploadingDatatotheCluster-2.BasicscpSyntax)
    - [3. Upload a Single File](#UploadingDatatotheCluster-3.UploadaSingleFile)
    - [4. Upload an Entire Directory](#UploadingDatatotheCluster-4.UploadanEntireDirectory)
    - [5. Verify the Transfer](#UploadingDatatotheCluster-5.VerifytheTransfer)
    - [6. Common Tips](#UploadingDatatotheCluster-6.CommonTips)

# Upload Using the `scp` command

This guide explains how to transfer files from your local machine to the Chip cluster using the `scp` (secure copy) command.

---

## Prerequisites

- You have an **account** on the HPC cluster.
- You know your **cluster username** and **pi name.**
- `scp` is installed on your local machine (Usually included by default on macOS, Linux, and available via SSH tools on Windows).
- You have the **full path** on the cluster where you want to upload your data.

---

## Step-by-Step Instructions

### 1. Open a Terminal

On your local machine, open a terminal or command prompt.

---

### 2. Basic `scp` Syntax

`scp` works with the following pattern:

```java
scp [OPTIONS] <local_path> <username>@<cluster_hostname>:<remote_path>
```

Where:

- `<local_path>` = path to the file or directory on your local machine
- `<username>` = your Chip username
- `<cluster_hostname>` = address of the cluster login node
- `<remote_path>` = target destination path on the cluster

---

### 3. Upload a Single File

Example:

```java
scp /path/to/local/file.txt username@chip.rs.umbc.edu:/path/on/cluster/
```

---

### 4. Upload an Entire Directory

Add the `-r` option to copy recursively:

```java
scp -r /path/to/local/directory username@chip.rs.umbc.edu:/path/on/cluster/
```

---

### 5. Verify the Transfer

After upload, log into the cluster:

```java
ssh username@chip.rs.umbc.edu
```

Then check the target directory to ensure the files arrived correctly.

---

### 6. Common Tips

- Ensure you have **permission** to write to the remote path.
- Large transfers may be faster and more reliable using tools like `rsync`.
- If your connection is slow, consider compressing files before transfer.

---

> **Info:** 
>
> **Note:** Replace example paths, usernames, and hostnames above with your actual cluster details.
