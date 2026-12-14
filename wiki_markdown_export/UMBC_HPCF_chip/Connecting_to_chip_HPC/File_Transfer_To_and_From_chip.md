---
page_id: "1161756678"
title: "File Transfer To and From chip"
breadcrumb: "UMBC HPCF - chip > Connecting to chip HPC > File Transfer To and From chip"
updated_at: "2025-07-22T02:05:26.804Z"
version: 12
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1161756678/File+Transfer+To+and+From+chip"
---

# File Transfer To and From chip

This page introduces users to different methods of transferring files to and from the chip cluster.

---

# Table of Contents

- [Table of Contents](#FileTransferToandFromchip-TableofContents)
- [Command Line Users: scp](#FileTransferToandFromchip-CommandLineUsers:scp)
  - [scp: File transfer to chip](#FileTransferToandFromchip-scp:Filetransfertochip)
  - [scp: File transfer from chip](#FileTransferToandFromchip-scp:Filetransferfromchip)
- [Command Line Users: rsync](#FileTransferToandFromchip-CommandLineUsers:rsync)
  - [rsync: File transfer to chip](#FileTransferToandFromchip-rsync:Filetransfertochip)
  - [rsync: File transfer from chip](#FileTransferToandFromchip-rsync:Filetransferfromchip)
- [Command Line Users: Midnight Commander](#FileTransferToandFromchip-CommandLineUsers:MidnightCommander)
  - [Connecting to chip](#FileTransferToandFromchip-Connectingtochip)
  - [Transferring Files](#FileTransferToandFromchip-TransferringFiles)
- [Graphical User Interface Software (Windows): WinSCP](#FileTransferToandFromchip-GraphicalUserInterfaceSoftware(Windows):WinSCP)
  - [Connecting to chip](#FileTransferToandFromchip-Connectingtochip.1)
  - [Transferring Files](#FileTransferToandFromchip-TransferringFiles.1)

---

# Command Line Users: scp

A basic command available on most Unix (Linux, Mac, etc.) machines and some other operating systems. For more information on this command, run “man scp” on your terminal to see the manual page.

## scp: File transfer to chip

Ensure you have your account set up and access configured as detailed in [Getting Started on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1112506439/Getting+Started+on+chip). At that point you can transfer files directly to chip, such as code, data sets, etc. directly from your terminal window.

Open a terminal and run the following:

```java
$ scp /my/file.txt userid@chip.rs.umbc.edu:/target/directory
```

You will then be prompted for your password in the way as when accessing via ssh.

If you are not on campus wifi or the VPN, you may be prompted for a Duo login.

- For more information on UMBC’s VPN: [Getting Connected with the UMBC GlobalProtect VPN](https://umbc.atlassian.net/wiki/spaces/faq/pages/30754220/How+do+I+get+connected+with+the+UMBC+GlobalProtect+VPN)
- For more information on UMBC’s Duo login: [Multi-Factor Authentication with DUO](https://umbc.atlassian.net/wiki/spaces/faq/pages/30743265/Multi-Factor+Authentication+with+DUO)

You will need to repeat these steps for every scp command you issue.

## scp: File transfer from chip

The process to retrieve files from chip is very similar. Run the following:

```java
$ scp userid@chip.rs.umbc.edu:/target/file .
```

You will be prompted for your password and Duo login as above. The " . " will place the file in your current working directory; you may specify a /target/location instead.

---

# Command Line Users: rsync

A more robust alternative to scp is rsync, as if there is a network issue you can still finish your file transfer. For more information on this command, run “man rsync” on your terminal to see the manual page.

## rsync: File transfer to chip

Ensure you have your account set up and access configured as detailed in [Getting Started on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1112506439/Getting+Started+on+chip). At that point you can transfer files directly to chip, such as code, data sets, etc. directly from your terminal window.

Open a terminal and run the following:

```java
$ rsync -av --progress --partial /my/file.txt userid@chip.rs.umbc.edu:"/target/directory"
```

You will then be prompted for your password in the way as when accessing via ssh.

If you are not on campus wifi or the VPN, you may be prompted for a Duo login.

- For more information on UMBC’s VPN: [Getting Connected with the UMBC GlobalProtect VPN](https://umbc.atlassian.net/wiki/spaces/faq/pages/30754220/How+do+I+get+connected+with+the+UMBC+GlobalProtect+VPN)
- For more information on UMBC’s Duo login: [Multi-Factor Authentication with DUO](https://umbc.atlassian.net/wiki/spaces/faq/pages/30743265/Multi-Factor+Authentication+with+DUO)

You will need to repeat these steps for every rsync command you issue.

If the file transfer fails and --partial is set, the target file will be named as the actual file name (i.e. FileYouAreSending.txt), even though the file is not complete. You can later complete the transfer by running rsync again with either --append or --append-verify:

```java
$ rsync -av --progress --append /my/file.txt userid@chip.rs.umbc.edu:"/target/directory"
```

## rsync: File transfer from chip

The process to retrieve files from chip is very similar. Run the following:

```java
$ rsync -av --progress --partial userid@chip.rs.umbc.edu:"/target/file" .
```

You will be prompted for your password (and Duo login if not on campus or VPN) as above. The " . " will place the file in your current working directory; you may specify a /target/location instead.

If the file transfer fails and --partial is set, the target file will be named as the actual file name (i.e. FileYouAreSending.txt), even though the file is not complete. You can later complete the transfer by running rsync again with either --append or --append-verify:

```java
$ rsync -av --progress --append /my/file.txt userid@chip.rs.umbc.edu:"/target/directory"
```

---

# Command Line Users: Midnight Commander

GNU Midnight Commander (or `mc`) is a visual, dual-pane file manager. It is released under the GNU General Public License and therefore qualifies as Free Software. For more information and instructions on how to install and use the program, see the Midnight Commander Website: <https://midnight-commander.org/>. Even though it is a terminal utility, it has the advantage of using the mouse to navigate the program.

## Connecting to chip

To connect to chip, first make sure you are in the directory on your workstation from which you want to transfer files to/from chip. After that start Midnight commander by typing `mc`. You should get a window similar to the one below (the color scheme may be different):

![Screenshot 2025-05-15 at 16.26.56.png](https://umbc.atlassian.net/wiki/download/attachments/1161756678/Screenshot%202025-05-15%20at%2016.26.56.png?api=v2)

This will show a list of files on the left-hand and right-hand sides (LHS/RHS). At the moment they will both be the current working directory, i.e., the directory you were in when you started Midnight Commander. Using your mouse or the ***F9*** key followed by the “***R***” key, open the dropdown menu *Right >> Shell* Link as shown below:

![Screenshot 2025-05-15 at 16.33.14.png](https://umbc.atlassian.net/wiki/download/attachments/1161756678/Screenshot%202025-05-15%20at%2016.33.14.png?api=v2)

In the box that appears enter `sh://userid@chip.rs.umbc.edu:/target/directory` where “/target/directory” is the path on chip which Midnight Commander will open in the right pane. This is very similar to the command issued when SSHing into chip.

![Screenshot 2025-05-15 at 16.43.38.png](https://umbc.atlassian.net/wiki/download/attachments/1161756678/Screenshot%202025-05-15%20at%2016.43.38.png?api=v2)

You will then be prompted for your password in the way as when accessing via ssh.

If you are not on campus wifi or the VPN, you may be prompted for a Duo login.

- For more information on UMBC’s VPN: [Getting Connected with the UMBC GlobalProtect VPN](https://umbc.atlassian.net/wiki/spaces/faq/pages/30754220/How+do+I+get+connected+with+the+UMBC+GlobalProtect+VPN)
- For more information on UMBC’s Duo login: [Multi-Factor Authentication with DUO](https://umbc.atlassian.net/wiki/spaces/faq/pages/30743265/Multi-Factor+Authentication+with+DUO)

## Transferring Files

You can navigate through folders using your keys or mouse (Press ***F1*** to access documentation within Midnight Commander) and use the ***Tab*** key to switch between the left and right panes. In this example if you are in the left pane, you will transfer from your workstation to chip, and if you are in the right pane you will transfer from chip to your workstation. To transfer a file or folder, highlight it (see below) in the left/right pane, then press ***F5*** to copy the file or ***F6*** to move (you will transfer data to the opposite pane). You will be prompted with a dialog box (see below). If you are happy with the options click “OK”. The transfer will then begin. To delete a file press ***F8*** and to make a new directory press ***F7***. When you have finished press ***F10*** to quit out of Midnight Commander.

![Screenshot 2025-05-15 at 16.59.48.png](https://umbc.atlassian.net/wiki/download/attachments/1161756678/Screenshot%202025-05-15%20at%2016.59.48.png?api=v2)![Screenshot 2025-05-15 at 16.59.26.png](https://umbc.atlassian.net/wiki/download/attachments/1161756678/Screenshot%202025-05-15%20at%2016.59.26.png?api=v2)

# Graphical User Interface Software (Windows): WinSCP

WinSCP is a freeware SCP, SFTP, and FTP client for Microsoft Windows and works similarly to Midnight Commander, but through a graphical user interface (GUI) in Windows. For more information and instructions on how to download, install, and use the program, see the WinSCP Website: <https://winscp.net/eng/index.php>.

## Connecting to chip

To connect to chip, you will need to configure a new session using the “Login” dialog. This will appear automatically when you start the program or can be invoked by clicking on the “New Tab” button. You will need to enter the information for the connection as shown below:

![WinSCP-1.png](https://umbc.atlassian.net/wiki/download/attachments/1161756678/WinSCP-1.png?api=v2)

You will need to replace “userid” with your UMBC username. Do **not** enter a password and click on the “Save” button. You will be prompted to give the connection a name. The default will be something like “userid@chip.rs.umbc.edu“. This will save the connection for future use in the white box on the left hand side of the login dialog box. When you ready select the connection and press “Login”.

You will be prompted for your password. If you are not on campus wifi or the VPN, you may be prompted for a Duo login.

- For more information on UMBC’s VPN: [Getting Connected with the UMBC GlobalProtect VPN](https://umbc.atlassian.net/wiki/spaces/faq/pages/30754220/How+do+I+get+connected+with+the+UMBC+GlobalProtect+VPN)
- For more information on UMBC’s Duo login: [Multi-Factor Authentication with DUO](https://umbc.atlassian.net/wiki/spaces/faq/pages/30743265/Multi-Factor+Authentication+with+DUO)

## Transferring Files

Similar to Midnight Commander, the interface is split in two panels with your local files on the left hand side and the chip folder on the right hand side. Navigate to the desired location on both the local and remote panels. To make a transfer to chip, select the files folders on the left hand side in the local panel, then press the “Upload” button just above the panel. This will upload your selection to the the remote folder you have open on chip in the remote panel. To download simply select files in the remote panel and then press the “Download” button. This will download your selection from chip to the local folder you have open on your computer in the left hand panel.

![WinSCP-2.png](https://umbc.atlassian.net/wiki/download/attachments/1161756678/WinSCP-2.png?api=v2)
