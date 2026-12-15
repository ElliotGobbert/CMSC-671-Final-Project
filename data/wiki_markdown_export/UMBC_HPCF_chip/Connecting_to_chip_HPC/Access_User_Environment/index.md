---
page_id: "1033437227"
title: "Access & User Environment"
breadcrumb: "UMBC HPCF - chip > Connecting to chip HPC > Access & User Environment"
updated_at: "2025-09-08T18:24:55.726Z"
version: 7
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1033437227/Access+User+Environment"
---

# Access & User Environment

**Page Contents**

- [Login, User, and Group Information](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033437227/Access+User+Environment#Login%2C-User%2C-and-Group-Information)
- [Accessing Chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033437227/Access+User+Environment#Accessing-Chip)
- [User Environment](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033437227/Access+User+Environment#User-Environment)

  - [Home Directory](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033437227/Access+User+Environment#Home-directory)

---

## Login, User, and Group Information

Users who have not logged in to chip before should request an account on chip by creating a ticket. To create a ticket, helpful information can be found in the ‘Requesting an User Account on Chip’ page ([Requesting an Account](https://umbc.atlassian.net/wiki/spaces/faq/pages/1464467471/How+do+I+request+a+Chip+Account)).

Your chip cluster login credentials are the same credentials used for single sign-on for the UMBC portals. Consider your username as `$USER` in this document.

Further more, your user account was created with a primary group affiliation. Some users also may have additional supplementary group affiliation. In either case, that group name most likely matches the regex `(pi_)([a-z]{1,}[0-9]{0,})`. Consider the substring following the underscore (“\_”) as `$GROUP` in this document. For example, a `GROUP=doit` corresponds to the group `pi_doit`.

## Accessing Chip

The chip HPC cluster is accessed through the terminal interface. In order to log in, you must start by opening your terminal application and logging into the cluster environment using: `ssh $USER@chip.rs.umbc.edu`

- Start by opening a terminal on your local machine.

  - This can be done by accessing the search function of your machine.

    - Mac/Linux: “CMD” + “space”
    - Windows: Windows Key
  - Typing “terminal”, and hitting enter.
- Once you’ve opened a new terminal, you’ll want to use `ssh` (secure socket shell) to access the cluster.

  - Type into the terminal `ssh $USER@chip.rs.umbc.edu`
  - For example, my UMBC username is mb17 so in the terminal I would type `ssh mb17@chip.rs.umbc.edu`
  - You’ll then be prompted to enter your UMBC password.
  - If you are not on campus WiFi or the VPN, you may be prompted for a duo login.

    - For more information on UMBC’s VPN: [How do I get connected with the UMBC GlobalProtect VPN?](https://umbc.atlassian.net/wiki/spaces/faq/pages/30754220/How+do+I+get+connected+with+the+UMBC+GlobalProtect+VPN)
  - For more information UMBC’s Duo login: [Multi-Factor Authentication with DUO](https://umbc.atlassian.net/wiki/spaces/faq/pages/30743265/Multi-Factor+Authentication+with+DUO)
  - The whole thing should look something like the following:

    ![image-20250407-191806.png](https://umbc.atlassian.net/wiki/download/attachments/1033437227/image-20250407-191806.png?api=v2)
  - When you first login, you’ll notice something similar to the following:
- ![Untitled.png](https://umbc.atlassian.net/wiki/download/attachments/1033437227/Untitled.png?api=v2)
  - This is the Message-of-the-Day (MotD), which can sometimes contain information about the cluster status, so remember to check it when logging in.

## User Environment

When logging into `chip` for the first time, you will be dropped into what is called a “login node” (sometimes referred to as “user nodes” or “edge nodes”). This is from where you will be interacting with chip’s resources.

### Home directory

After login, you are dropped into **your** home directory.

```java
[desposi1@chip ~]$ pwd
/home/desposi1
```

This is a space that no one else (except system administrators) has access to. Additionally, it is highly limited in space, only allowing you to store up to 500 MB of data. You should avoid storing large amounts of data in this space, because if you fill it up, you will be unable to create new directories, files, or even preventing you from logging into chip. The amount of space available can be viewed with the following command:

```java
[desposi1@chip ~]$ df -h /home/desposi1
Filesystem                            Size  Used Avail Use% Mounted on
nfs.iss:/ifs/data/chip/home/desposi1  500M   63M  438M  13% /home/desposi1
```

**See also**

[Storage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072267344/Storage)

[How to check home directory usage on chip?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1104609306/How+to+check+home+directory+usage+on+chip)

[What to do if I run out of space in my chip home directory?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1118765095/What+to+do+if+I+run+out+of+space+in+my+chip+home+directory)

### Research Storage

[Storage](https://umbc.atlassian.net/wiki/spaces/faq/pages/1072267344/Storage)

- [How do I request a Chip Account?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1464467471/How+do+I+request+a+Chip+Account)
