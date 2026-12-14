---
page_id: "1412956168"
title: "SSH Port Forwarding/SSH Tunneling"
breadcrumb: "UMBC HPCF - chip > Available Software and Packages on chip (Not University-wide) > SSH Port Forwarding/SSH Tunneling"
updated_at: "2026-04-13T15:06:47.722Z"
version: 1
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1412956168/SSH+Port+Forwarding+SSH+Tunneling"
---

# SSH Port Forwarding/SSH Tunneling

# Port Forwarding

Port forwarding is a networking technique that lets a device outside the user’s local network connect to a specific device or service inside that network by mapping an external port to an internal IP address and port. Without port forwarding, services behind firewalls cannot be accessed from outside the firewall.

Some programs ran on `chip`, such as Jupyter Notebooks, requires the user to access the program from a port opened by the software. However, these ports are inaccessible from outside of the cluster environment. To access these types of programs, you must use SSH port forwarding to securely forward the network traffic to your local machine.

# SSH Port Forwarding

SSH port forwarding sends traffic from a port on the user’s local machine through an encrypted SSH connection, and forwards it to a port on a remote system. Because the traffic is sent through SSH, the connection is secure and encrypted.

There are 3 main types of SSH Port Forwarding/SSH Tunneling: Local port forwarding, Remote port forwarding, and Dynamic port forwarding.

In Local port forwarding, a port on the user’s local machine is forwarded through SSH to a remote machine’s port.

On chip, all of the services that require SSH port forwarding require local port forwarding. It is described it detail below.

## Local Port Forwarding

Local Port Forwarding allows a user to connect to a service *on the cluster* (or internal network) from their own machine. The generic command to do this is shown below:

```java
ssh -L LOCAL_PORT:TARGET_HOST:TARGET_PORT username@chip.rs.umbc.edu
```

Here,

- `-L` sets up local port forwarding by telling SSH to take a port on the user’s local machine and forward anything sent to it through the SSH tunnel to a specific host and port on the remote side
- `LOCAL_PORT` → is the port on *the* user’s computer (e.g., 8080)
- `TARGET_HOST` → is the host reachable *from the cluster* (e.g., localhost, or another internal node), and
- `TARGET_PORT` → is the service’s port (e.g., 8888 for Jupyter)

![SSH_Tunnelling.png](https://umbc.atlassian.net/wiki/download/attachments/1412956168/SSH_Tunnelling.png?api=v2)

# Services Requiring SSH Port Forwarding

## Connecting to Jupyter Notebook on chip

To access a Jupyter notebook running on chip, one can run the following command (after executing steps 1-5 from [How do I run a new jupyter notebook on chip?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1104805915/How+do+I+run+a+new+jupyter+notebook+on+chip)

```java
ssh -N -f -L 17560:c18-30:17560 user1@chip.rs.umbc.edu
```

Here,

- `-L` sets up local port forwarding by telling SSH to take a port on the user’s local machine and forward anything sent to it through the SSH tunnel to a specific host and port on the remote side
- `-N` opens the connection only for tunneling/forwarding, not to get an interactive shell
- `-f` tells SSH to go into the background after the connection is established
- `17560` is the port on the local/user’s computer
- `c18-30` is the destination host as seen from the SSH server (`chip.rs.umbc.edu`) - in this case a worker node on chip
- `17560` is the port on worker node`c18-30` the user wants to reach
- `user1` is the UMBC user ID of the user
- `chip.rs.umbc.edu` is the SSH gateway host the user logs into first

Any connection the user makes to `localhost:17560` on their local machine will be securely forwarded over SSH to `chip.rs.umbc.edu`, and from there to `c18-30:17560` inside the cluster network.
