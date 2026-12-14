---
page_id: "1105002503"
title: "How to check research volume usage on chip?"
breadcrumb: "UMBC HPCF - chip > Connecting to chip HPC > User Environment > How to check research volume usage on chip?"
updated_at: "2025-04-10T13:47:59.138Z"
version: 2
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1105002503/How+to+check+research+volume+usage+on+chip"
---

# How to check research volume usage on chip?

Occasionally, you may want to check on how much space your group has left on its research volume. When this happens you can check the amount of storage left on a research device by running the command “df -h” on the device. There are two ways to do this:

1. Pass the research volume location as an argument

```java
[mb17@chip ~]$ df -h /umbc/rs/doit
Filesystem                             Size  Used Avail Use% Mounted on
nfs.iss.rs.umbc.edu:/ifs/data/rs/doit  500G  138G  363G  28% /umbc/rs/doit
```

2. Change your directory to the research volume, and then run the command from there

```java
[mb17@chip ~]$ doit_common
[mb17@chip common]$ df -h ./
Filesystem                             Size  Used Avail Use% Mounted on
nfs.iss.rs.umbc.edu:/ifs/data/rs/doit  500G  138G  363G  28% /umbc/rs/doit
[mb17@chip common]$
```
