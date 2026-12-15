---
page_id: "2577235969"
title: "How to Receive Slurm Updates via Email"
breadcrumb: "UMBC HPCF - chip > Slurm > How to Receive Slurm Updates via Email"
updated_at: "2026-09-14T15:30:20.241Z"
version: 2
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/2577235969/How+to+Receive+Slurm+Updates+via+Email"
---

# How to Receive Slurm Updates via Email

Slurm jobs has the ability to send emails to your UMBC email to receive updates on your completed/terminated jobs and the details of the completion/termination.

Here is a sample example and output:

![Screenshot 2026-09-14 104931.png](https://umbc.atlassian.net/wiki/download/attachments/2577235969/Screenshot%202026-09-14%20104931.png?api=v2)![Screenshot 2026-09-14 104955.png](https://umbc.atlassian.net/wiki/download/attachments/2577235969/Screenshot%202026-09-14%20104955.png?api=v2)![Screenshot 2026-09-14 105015.png](https://umbc.atlassian.net/wiki/download/attachments/2577235969/Screenshot%202026-09-14%20105015.png?api=v2)

### How to Configure Slurm Mailing?

Slurm jobs that can output results to an email are the **--mail-user** and **--mail-type** flags in the job file. These flags will allow users to receive updates according to the **--mail-type** flag. Some examples of the **--mail-type** flag are as following:

- **ALL** - same output as BEGIN, END, FAIL, REQUEUE, STAGE\_OUT
- **BEGIN** - when the job begins
- **END** - immediately when the job ends successfully
- **FAIL** - when the job fails
- **REQUEUE** - when the job has been requeued
- **STAGE\_OUT** - when the job ends and the output is available
- **TIME\_LIMIT** - when the job reaches the time limit

The **--mail-user** should be your UMBC email address as the destination of the emails (ex. user@umbc.edu)
