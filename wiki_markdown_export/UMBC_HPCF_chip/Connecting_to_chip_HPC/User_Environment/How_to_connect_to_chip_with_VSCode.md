---
page_id: "1141800970"
title: "How to connect to chip with VSCode?"
breadcrumb: "UMBC HPCF - chip > Connecting to chip HPC > User Environment > How to connect to chip with VSCode?"
updated_at: "2025-11-19T14:52:49.625Z"
version: 4
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1141800970/How+to+connect+to+chip+with+VSCode"
---

# How to connect to chip with VSCode?

## Connecting to chip with VSCode

When connecting to chip via SSH, it is recommended to utilize Global Protect VPN in order to bypass Duo 2FA. [See more](https://umbc.atlassian.net/wiki/x/B4CQQw)

1. Install VSCode on your local PC as normal
2. Install the [Remote - SSH](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh) Visual Studio Code extension to enable remote SSH support
3. Configure Remote SSH Settings

   1. Under File > Preferences > Settings, search for “Server Install Path”, you’ll see an option that looks like the following:

      ![image-20250410-155451.png](https://umbc.atlassian.net/wiki/download/attachments/1141800970/image-20250410-155451.png?api=v2)
   2. Click 'Add Item'
   3. Key: Enter remote host - `chip.rs.umbc.edu`
   4. Value: Enter config file path - `/umbc/rs/$PI_GROUP/users/$USER`

      ![image-20251119-145114.png](https://umbc.atlassian.net/wiki/download/attachments/1141800970/image-20251119-145114.png?api=v2)
   5. Click Ok
4. Configure SSH host

   1. In the VSCode Sidebar, you should now see an option for Remote Explorer, click this
   2. Next to SSH, click the plus button to add New Remote
   3. Enter SSH command: `ssh $USER@chip.rs.umbc.edu`
   4. Select SSH config file to update (the default option should be fine)
5. Now you should see the remote listed in the sidebar, click ‘Connect in current window’

   1. Select Platform of remote host: Linux
   2. Accept SSH fingerprint (if requested)
   3. Enter your UMBC password to log in to your account
   4. Approve the Duo request
6. Now you should be logged in! To get started, you can open a folder in the Explorer sidebar to start editing code

## Common VSCode Issues

When Visual Studio Code connects to a remote server, it creates a hidden folder called .vscode-server in your home directory. This folder allows VS Code to securely connect to the remote machine and install any required extensions. However, over time, the .vscode-server folder can grow in size and may exceed your home directory’s 500MB storage quota.

When this happens, VS Code will repeatedly attempt (and fail) to copy important files to the remote server, resulting in connection issues and login failures.

To prevent this and ensure a smooth connection to chip through VS Code, follow the steps below to move the .vscode-server folder to your research volume, which has more available storage.

1. Configure Remote SSH Settings

   1. Under File > Preferences > Settings, search for “Server Install Path”, you’ll see an option that looks like the following:

      ![image-20250410-155451.png](https://umbc.atlassian.net/wiki/download/attachments/1141800970/image-20250410-155451.png?api=v2)
   2. Click 'Add Item'
   3. Key: Enter remote host - `$USER@chip.rs.umbc.edu`
   4. Value: Enter config file path - `/umbc/rs/$PI_GROUP/users/$USER`

      ![Screenshot 2025-08-07 162455.png](https://umbc.atlassian.net/wiki/download/attachments/1141800970/Screenshot%202025-08-07%20162455.png?api=v2)
   5. Click Ok

Now attempt to open the SSH Connection in VSCode. After logging in, it should open, and if you go to the location that your told VSCode to store your server, you should see the .vscode-remote folder!
