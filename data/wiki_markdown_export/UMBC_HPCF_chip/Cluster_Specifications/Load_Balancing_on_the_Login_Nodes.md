---
page_id: "1456111618"
title: "Load Balancing on the Login Nodes"
breadcrumb: "UMBC HPCF - chip > Cluster Specifications > Load Balancing on the Login Nodes"
updated_at: "2025-09-04T15:55:55.932Z"
version: 1
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1456111618/Load+Balancing+on+the+Login+Nodes"
---

# Load Balancing on the Login Nodes

# Login Node Load Balancing

## Overview

The cluster uses a round-robin approach to distribute users across login nodes.

## Current Configuration

- Number of Login Nodes: 2 (with a third node planned)
- Load Balancing Method: Round-Robin (i.e moves from login node to login node for every user)

## Key Characteristics

- Users are distributed sequentially across available login nodes
- Sticky Sessions: Attempts to maintain user on the same node during an active session

  - Some exceptions may occur, causing session migration

## DNS Resolution

- `chip.rs.umbc.edu` resolves to the load balancer
- Load balancer does not accept ping packets

## Session Management

- Idle Timeout: 2 hours
- Users will be automatically disconnected after 2 hours of inactivity on the login nodes

## Connectivity Notes

- Connecting to `chip.rs.umbc.edu` may result in being placed on different login nodes
- Potential side effects:

  - Occasional unexpected port forwarding
  - Brief session interruptions during node switching

## Troubleshooting

- If experiencing connection issues:

  1. Reconnect
  2. Check current active login node
  3. Verify network configuration
