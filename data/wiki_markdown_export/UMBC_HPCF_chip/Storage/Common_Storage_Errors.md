---
page_id: "1330806818"
title: "Common Storage Errors"
breadcrumb: "UMBC HPCF - chip > Storage > Common Storage Errors"
updated_at: "2025-12-17T19:29:54.106Z"
version: 2
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1330806818/Common+Storage+Errors"
---

# Common Storage Errors

| **Error Message** | **Likely Cause** | **Suggested Fix** |
| --- | --- | --- |
| `OSError: [Errno 28] No space left on device` | Disk is full (home, scratch, or temp directories) | Run `df -h`, delete unused files, move outputs to `/scratch`, clean `.cache`, `wandb`, or logs |
| `RuntimeError: DataLoader worker ... exited unexpectedly` | Too many `num_workers` in DataLoader, I/O bottleneck, or memory exhaustion | Set `num_workers=0` or `1`, move data to local SSD, reduce batch size |
| `CUDA out of memory` with disk/cache logs | Disk I/O bottlenecks during checkpointing or tensor caching | Avoid excessive logging/checkpointing…. |
| `PermissionError: [Errno 13] Permission denied` | Writing to a read-only or restricted directory | Only write to home/scratch; check permissions with `ls -la` |
| `IOError: [Errno 5] Input/output error` / `Stale NFS file handle` | NFS/network drive issue, disconnection, or heavy contention | Copy data to local/scratch space, avoid parallel I/O from NFS |
| `tar: write error: No space left on device` | Attempting to compress files in a full directory | Redirect tar output to `/scratch`, exclude large files |
| Temporary directories full (`/tmp`, `/dev/shm`) | Preprocessing, DataLoader, or caching overflows shared temp space | Use `export TMPDIR=/scratch/$USER/tmp`, monitor with `df -h /tmp` |
| `BrokenPipeError` during DataLoader operations | I/O backend too slow, too many parallel reads | Reduce `num_workers`, use SSD, pre-load or memory-map dataset |
