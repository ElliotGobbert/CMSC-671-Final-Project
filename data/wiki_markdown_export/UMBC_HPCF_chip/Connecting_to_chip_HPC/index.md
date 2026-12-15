---
page_id: "1219461147"
title: "Connecting to chip HPC"
breadcrumb: "UMBC HPCF - chip > Connecting to chip HPC"
updated_at: "2026-10-22T16:02:12.331Z"
version: 23
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1219461147/Connecting+to+chip+HPC"
---

# Connecting to chip HPC

**Table of Contents**

- [Overview](#ConnectingtochipHPC-Overview)
  - [Requesting a User Account on chip](#ConnectingtochipHPC-RequestingaUserAccountonchip)
    - [How to Request an Account](#ConnectingtochipHPC-HowtoRequestanAccount)
    - [Information Needed for Request](#ConnectingtochipHPC-InformationNeededforRequest)
  - [Accessing the chip Cluster](#ConnectingtochipHPC-AccessingthechipCluster)
    - [Structure](#ConnectingtochipHPC-Structure)
  - [Concurrent SSH Connections](#ConnectingtochipHPC-ConcurrentSSHConnections)
    - [Login Node Resource Limit](#ConnectingtochipHPC-LoginNodeResourceLimit)
    - [VSCode Server Connections](#ConnectingtochipHPC-VSCodeServerConnections)
  - [Related Resources](#ConnectingtochipHPC-RelatedResources)
  - [Back to Main Page](#ConnectingtochipHPC-BacktoMainPage)

**Related Articles**

- [File Transfer To and From chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1161756678/File+Transfer+To+and+From+chip)
- [Accessing GUI Applications on Chip Using X11 Forwarding](https://umbc.atlassian.net/wiki/spaces/faq/pages/1202749443/Accessing+GUI+Applications+on+Chip+Using+X11+Forwarding)
- [User Environment](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072693277/User+Environment)
- [How can I avoid duo when logging into Chip?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1133543431/How+can+I+avoid+duo+when+logging+into+Chip)
- [How to request a user/group account on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1327431728/How+to+request+a+user+group+account+on+chip)
- [How to check research volume usage on chip?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1105002503/How+to+check+research+volume+usage+on+chip)
- [Removing Users from Chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1357283329/Removing+Users+from+Chip)

# Overview

This page serves as a comprehensive guide for users to understand how to access the `chip` cluster, what credentials are required, and what to expect in their initial environment. The `chip` cluster is the sole High Performance Computing Facility (HPCF) at UMBC as of April 2025.

## Requesting a User Account on chip

To access the `chip` cluster, every user account must be part of a group affiliated with a lab, course, or special project. These cluster groups can only be requested by faculty or staff.

### **How to Request an Account**

If you have not logged in to `chip` before, you must request an account by [creating a ticket](https://rtforms.umbc.edu/rt_authenticated/doit/DoIT-support.php?auto=Research%20Computing) (Research Computing Action: High Performance Cluster, HPC Action: User Account Creation/Modification).Detailed instructions can be found here:

[How to Request a Chip Account](https://umbc.atlassian.net/wiki/spaces/faq/pages/1327431728/How+to+request+a+user+group+account+on+chip).

### **Information Needed for Request**

#### **For New Groups (Faculty/Staff)**

You will need to indicate if the group is for a class or a research lab. For classes, provide the class name; for research, provide a project title and abstract. The requester is automatically provisioned as a user within the new group.

#### **To Join an Existing Group (Students)**

Select "High Performance Computing" under "Research Computing Action" and "User Account Creation/Modification" under "HPC Action". You will need to provide your PI's UMBC email (the group owner), the project title, project abstract, and relevant fields of research.

#### **Approval Process**

Your request ticket is sent to DoIT staff and awaits approval from the group owner. Once approved, your `chip` account should be created within three business days.

*Note:* If you previously had access to the `taki` or `ada` clusters, you likely already have an account on `chip.`

## Accessing the chip Cluster

Click here for information on how to access Chip from your computer: [**Accessing Chip**](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033437227/Access+User+Environment)

#### **To check your home directory usage:** [How to check home directory usage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1104609306/How+to+check+home+directory+usage+on+chip)

#### **HPCF Research Volumes (/umbc/rs/$GROUP)**

In addition to your home directory, `chip` provides **research volumes with significant storage space**, typically starting at 250GB or 1TB for new groups.

All users within a PI's group have access to these volumes.

These volumes are where you should store the majority of your data and projects.

### **Structure**

For more information on how the User Environment is set up: [User Environment](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072693277/User+Environment)

## Concurrent SSH Connections

Users can establish **concurrent SSH connections** to `chip` from multiple terminals or command prompts.

### **Login Node Resource Limit**

The cumulative hardware resources (core usage, memory) consumed by your SSH sessions on the login node must remain **below 2 GiB.**

### **VSCode Server Connections**

Running multiple instances of VSCode server connections can cause issues, and system administrators may kill these instances as needed.

## Related Resources

For more in-depth guidance on using the `chip` cluster, please refer to the following helpful pages and tutorials:

- [Getting Started on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1112506439/Getting+Started+on+chip)
- [Basic Slurm Commands](https://umbc.atlassian.net/wiki/spaces/faq/pages/1335951387/Basic+Slurm+Commands)
- [How to Compile on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1284276235/How+to+Compile+on+chip)
- [How to Run on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1325957222/How+to+Run+on+chip)
- <https://umbc.atlassian.net/wiki/x/AQCKV>
- [How to Edit Code on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1333854245/How+to+Edit+Code+on+chip) (including Emacs, Nano, Vim, VSCode)
- [Available Software and Packages on chip (Not University-wide)](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032880207/Available+Software+and+Packages+on+chip+Not+University-wide)
- [How to use modules](https://umbc.atlassian.net/wiki/spaces/faq/pages/1330053125/How+to+use+modules)
- [Storage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072267344/Storage) (including home directories, research volumes, and scratch space)

## [Back to Main Page](https://umbc.atlassian.net/wiki/spaces/faq/pages/1082589207/UMBC+HPCF+-+chip)
