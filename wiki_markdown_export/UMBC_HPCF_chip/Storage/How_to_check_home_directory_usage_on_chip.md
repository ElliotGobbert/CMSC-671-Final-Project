---
page_id: "1104609306"
title: "How to check home directory usage on chip?"
breadcrumb: "UMBC HPCF - chip > Storage > How to check home directory usage on chip?"
updated_at: "2025-04-10T13:47:38.190Z"
version: 3
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1104609306/How+to+check+home+directory+usage+on+chip"
---

# How to check home directory usage on chip?

User home directories are given 500 MB when the user account is provisioned on chip. If the home directory fills, user logins may fail and other aspects of the chip user environment may not work as expected.

As a rule, DoIT does not delete data. If a home directory is filled, the user must move or remove files from their home directory.

Note: Special care should be taken regarding the use of “hidden directories”, i.e., those beginning in “.”, as these are commonly filled while running conda, pip, and other software packages.

Any user can check the space used in their home directory by using the `df -h` command.

There are two ways to do this:

1. Use the home directory location as an argument to `df -h` …

```java
[mb17@chip common]$ df -h /home/mb17/
Filesystem                        Size  Used Avail Use% Mounted on
nfs.iss:/ifs/data/chip/home/mb17  500M  128K  500M   1% /home/mb17
```

2. Run `df -h .` from your home directory …

```java
[mb17@chip common]$ cd /home/mb17
[mb17@chip ~]$ df -h ./
Filesystem                        Size  Used Avail Use% Mounted on
nfs.iss:/ifs/data/chip/home/mb17  500M  128K  500M   1% /home/mb17
[mb17@chip ~]$
```
