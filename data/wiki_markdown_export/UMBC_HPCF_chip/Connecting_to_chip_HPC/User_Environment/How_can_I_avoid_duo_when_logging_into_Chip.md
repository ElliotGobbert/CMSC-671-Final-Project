---
page_id: "1133543431"
title: "How can I avoid duo when logging into Chip?"
breadcrumb: "UMBC HPCF - chip > Connecting to chip HPC > User Environment > How can I avoid duo when logging into Chip?"
updated_at: "2025-04-16T15:10:15.745Z"
version: 2
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1133543431/How+can+I+avoid+duo+when+logging+into+Chip"
---

# How can I avoid duo when logging into Chip?

Duo is a multi-factor authentication that adds an additional layer of security to your accounts. UMBC is required to use 2-factor authentication to remain compliant with security policy imposed on the University.

On Linux servers like Chip each connection is independent of another so completing DUO 2-Factor on one connection will not carry over to another and you will be prompted again. This is inherent to the design of the Linux authentication stack. This is very noticeable when copying multiple files with client software that makes connections for each copy rather than opening a single connection to move multiple files at one time.

It is possible to skip Duo authentication when logging in to chip if you are connected to UMBC GlobalProtect VPN.

Here are instructions on how to connect to the VPN from different devices:

[How do I connect via the GlobalProtect UMBC VPN on a Windows computer?](https://umbc.atlassian.net/wiki/spaces/faq/pages/30754056/How+do+I+connect+via+the+GlobalProtect+UMBC+VPN+on+a+Windows+computer)

[Connecting to the GlobalProtect VPN on a Mac](https://umbc.atlassian.net/wiki/spaces/faq/pages/1041727490/Connecting+to+the+GlobalProtect+VPN+on+a+Mac)

Before logging in, make sure you are connected to the VPN.

![image-20250415-153949.png](https://umbc.atlassian.net/wiki/download/attachments/1133543431/image-20250415-153949.png?api=v2)
