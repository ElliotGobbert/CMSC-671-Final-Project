---
page_id: "1139834903"
title: "How do I access ada research storage ?"
breadcrumb: "UMBC HPCF - chip > Storage > How do I access ada research storage ?"
updated_at: "2025-07-09T16:12:07.722Z"
version: 3
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1139834903/How+do+I+access+ada+research+storage"
---

# How do I access ada research storage ?

A user who are migrating from ada GPU cluster, your group had two different research storage. One is main research storage located in `/umbc/rs/$GROUP` and the second is Ada research volume `/nfs/ada/$GROUP`

On chip, you can access ada research volume `/nfs/ada/$GROUP`  in a new location at `/umbc/ada/$GROUP`. We have also created aliases, `$GROUP_ada`, for you to quickly access these directories.

## ada User directories

If you are new to Chip and didn’t have an account on ada. You will not have a user directory like migrated users. (`/umbc/ada/$GROUP/users/$USER`)

You can create your own user directory directory.

```java
[bbekele1@chip ~]$ cd /umbc/ada/$GROUP/users
[bbekele1@chip ~]$ mkdir bbekele1
```
