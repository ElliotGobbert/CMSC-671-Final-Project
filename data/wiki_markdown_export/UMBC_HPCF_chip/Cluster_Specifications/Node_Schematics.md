---
page_id: "1333821495"
title: "Node Schematics"
breadcrumb: "UMBC HPCF - chip > Cluster Specifications > Node Schematics"
updated_at: "2026-04-23T15:25:10.993Z"
version: 13
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1333821495/Node+Schematics"
---

# Node Schematics

- [CPU Node Schematics](#NodeSchematics-CPUNodeSchematics)
  - [Legend](#NodeSchematics-Legend)
    - [2018 Node Schematic](#NodeSchematics-2018NodeSchematic)
    - [2021 Node Schematic](#NodeSchematics-2021NodeSchematic)
    - [2024 Node Schematic](#NodeSchematics-2024NodeSchematic)
- [GPU Node Schematics](#NodeSchematics-GPUNodeSchematics)
  - [Legend](#NodeSchematics-Legend.1)
    - [2020 Node Schematic](#NodeSchematics-2020NodeSchematic)
    - [2024 Node Schematic (H100 Cards)](#NodeSchematics-2024NodeSchematic(H100Cards))
    - [2024 Node Schematic (L40S Cards)](#NodeSchematics-2024NodeSchematic(L40SCards))

For more information about the nodes on chip: [Cluster Specifications](https://umbc.atlassian.net/wiki/spaces/faq/pages/1289486353/Cluster+Specifications)

# CPU Node Schematics

## Legend

- **Text (e.g., "2021 Nodes"):** Node Generation/Year (2018/2021/2024)
- **Dashed Line Box:** Node (Complete Computing Unit)
- **Text (e.g., "Xeon Gold 6240R"):** CPU Model
- **Blue Rectangles:** DDR4 or DDR5 Memory Modules (RAM)
- **Grey Box:** CPU Socket
- **Lines between Grey Boxes:** Intel UPI Connections (Inter-Socket Communication)
- **Red Rectangles:** CPU Cores (number per socket specified by text, e.g., "Cores (24/Socket)")

### 2018 Node Schematic

![Xeon Gold 6140(2018 Nodes).png](https://umbc.atlassian.net/wiki/download/attachments/1333821495/Xeon%20Gold%206140(2018%20Nodes).png?api=v2)

- **CPUs:** 2x 18-core Intel(R) Xeon(R) Gold 6140 CPU @ 2.30GHz (Skylake)
- **CPU Memory:** 376 GB DDR4
- **Scratch Storage:** 72 GB

### 2021 Node Schematic

![Untitled-20250709-174118.png](https://umbc.atlassian.net/wiki/download/attachments/1333821495/Untitled-20250709-174118.png?api=v2)

- **CPUs:** 2x 24-core Intel(R) Xeon(R) Gold 6240R CPU @ 2.40GHz (Cascade Lake)
- **CPU Memory:** 187 GB DDR4
- **Scratch Storage:** 396 GB

### 2024 Node Schematic

![Untitled-20250709-174134.png](https://umbc.atlassian.net/wiki/download/attachments/1333821495/Untitled-20250709-174134.png?api=v2)

- **CPUs:** 2x 32-core Intel(R) Xeon(R) Gold 6548Y+ (Emerald Rapids)
- **CPU Memory:** 512/1024 GB DDR5
- **Scratch Storage:** 1.8 TB

# GPU Node Schematics

## Legend

- **Green Rectangles:** GPU Card (e.g., H100, RTX 2080Ti)
- **Text on/next to GPU Card:** GPU Memory (e.g., 100 GB HBM3)
- **Lines from CPU to GPU:** PCIe Connection
- **Line directly between GPUs:** NVLink Connection

### 2020 Node Schematic

![Xeon(R) Gold 6240R (2020 Nodes).png](https://umbc.atlassian.net/wiki/download/attachments/1333821495/Xeon(R)%20Gold%206240R%20(2020%20Nodes).png?api=v2)

- **CPUs:** 2x 24-core Intel(R) Xeon(R) Gold 6240R CPU @ 2.40GHz (Cascade Lake)
- **CPU Memory:** 384 GB DDR4
- **GPUs:** 8x RTX 2080Ti/6000/8000 (11/24/48 GB GDDR6 GPU memory each respectively)
- **Scratch Storage:** 1.9 TB
- **Key Interconnects:** Intel UPI (CPU-CPU), PCIe (CPU-GPU)

### 2024 Node Schematic (H100 Cards)

![](https://umbc.atlassian.net/wiki/download/attachments/1333821495/Xeon%20Gold%206548Y+(2024%20Nodes,%20H100).png?api=v2)

- **CPUs:** 2x 16-core Intel(R) Xeon(R) Gold 6548Y+ (Emerald Rapids)
- **CPU Memory:** 256 GB DDR5
- **GPUs:** 2x H100 (100 GB HBM3 GPU memory each)
- **Scratch Storage:** 7 TB
- **Key Interconnects:** Intel UPI (CPU-CPU), PCIe (CPU-GPU), **NVLink (GPU-GPU)**

### 2024 Node Schematic (L40S Cards)

![](https://umbc.atlassian.net/wiki/download/attachments/1333821495/Xeon%20Gold%206548Y+(2024%20Nodes,%20L40S).png?api=v2)

- **CPUs:** 2x 16-core Intel(R) Xeon(R) Gold 6548Y+ (Emerald Rapids)
- **CPU Memory:** 256 GB DDR5
- **GPUs:** 4x L40S (48 GB GDDR6 GPU memory each)
- **Scratch Storage:** 7 TB
- **Key Interconnects:** Intel UPI (CPU-CPU), PCIe (CPU-GPU)
