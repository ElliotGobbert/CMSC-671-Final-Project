---
page_id: "1330053125"
title: "How to use modules"
breadcrumb: "UMBC HPCF - chip > Available Software and Packages on chip (Not University-wide) > How to use modules"
updated_at: "2025-08-14T16:40:17.062Z"
version: 16
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1330053125/How+to+use+modules"
---

# How to use modules

- [Overview:](#Howtousemodules-Overview:)
  - [Load Modules:](#Howtousemodules-LoadModules:)
    - [Example:](#Howtousemodules-Example:)
  - [List Available Modules:](#Howtousemodules-ListAvailableModules:)
    - [How to see all available modules:](#Howtousemodules-Howtoseeallavailablemodules:)
      - [Example:](#Howtousemodules-Example:.1)
    - [How to see all modules:](#Howtousemodules-Howtoseeallmodules:)
      - [Example:](#Howtousemodules-Example:.2)
    - [Search Modules:](#Howtousemodules-SearchModules:)
      - [Example:](#Howtousemodules-Example:.3)
  - [How to see what modules you’re currently using:](#Howtousemodules-Howtoseewhatmodulesyou’recurrentlyusing:)
    - [Example:](#Howtousemodules-Example:.4)
  - [How to unload a module:](#Howtousemodules-Howtounloadamodule:)
    - [Example:](#Howtousemodules-Example:.5)
  - [How to reset modules:](#Howtousemodules-Howtoresetmodules:)
    - [Example:](#Howtousemodules-Example:.6)
  - [How to unload all modules:](#Howtousemodules-Howtounloadallmodules:)
    - [Example:](#Howtousemodules-Example:.7)

# Overview:

The chip cluster is divided up amongst different years of hardware, bought in 2018, 2021, and 2024. For more information:

[Cluster Specifications](https://umbc.atlassian.net/wiki/spaces/faq/pages/1289486353/Cluster+Specifications)

Only certain modules can be used on certain years of hardware, so it’s important to refer to this page to see what modules can be used on which years of hardware:

[Available Software and Packages](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032880207/Available+Software+and+Packages+on+chip+Not+University-wide)

## Load Modules:

Note: You can only load modules on compute nodes, not the login node. This means, if you’re on the “chip” node, you cannot load modules. You know you’re on the chip node when your terminal looks like this:

```java
[USERNAME@chip ~]$
```

The “chip” denotes that you are on the login node, called “chip”.

Loads a single module and its dependencies.

```java
module load MODULENAME
```

### Example:

module name: **intel**: 2021a

```plain
module load intel/2021a
```

---

## List Available Modules:

### How to see all available modules:

#### Example:

```java
module avail
```

![image-20250708-133206.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250708-133206.png?api=v2)

It will output a list of all available modules, which you can navigate through there. Alternatively, you can see all available modules here: [Available Software and Packages](https://umbc.atlassian.net/wiki/spaces/faq/pages/1032880207/Available+Software+and+Packages+on+chip+Not+University-wide)

### How to see all modules:

How to see all modules, not just ones available to you currently.

#### Example:

```java
module spider
```

![image-20250710-143753.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250710-143753.png?api=v2)

It will print all modules, not just available ones.

### Search Modules:

How to search for modules, with either **module avail** or **module spider**.

Search for a module amongst available modules:

```java
module avail MODULENAME
```

Search for a module amongst all modules:

```java
module spider MODULENAME
```

#### Example:

Module name: `intel/2021a`

```java
module avail intel/2021a
```

![image-20250710-143949.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250710-143949.png?api=v2)

Module name: `intel/2021a`

```java
module spider intel/2021a
```

![image-20250710-144103.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250710-144103.png?api=v2)

---

## How to see what modules you’re currently using:

Lists the modules that you are currently using.

### Example:

```java
module list
```

![image-20250708-133631.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250708-133631.png?api=v2)

After you load a module, say: **intel/2021a** from the previous example, **module list** may look like this:

![image-20250708-133754.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250708-133754.png?api=v2)

The reason there’s so many more modules after loading just one extra module, is because dependent modules are automatically loaded when loading a new module. You can see **intel/2021a** in 15).

---

## How to unload a module:

Unloads a single module.

```java
module unload MODULENAME
```

### Example:

module name: **intel**: 2021a

```java
module unload intel/2021a
```

**module list** before:

![image-20250708-134556.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250708-134556.png?api=v2)

**module list** after:

![image-20250708-134618.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250708-134618.png?api=v2)

As you can see, `15) (intel/2021a)` was removed, an important thing to note is that it’s dependencies do not get unloaded too, only the specified module.

---

## How to reset modules:

Resets all modules to the default slurm modules.

### Example:

Currently loaded module: **intel**: 2021a and it’s dependencies.

```java
module reset
```

**module list** before:

![image-20250708-135200.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250708-135200.png?api=v2)

**module list** after:

![image-20250708-135212.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250708-135212.png?api=v2)

---

## How to unload all modules:

Unloads all modules.

### Example:

```java
module purge
```

**module list** before:

![image-20250708-135200.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250708-135200.png?api=v2)

**module list** after:

![image-20250708-135449.png](https://umbc.atlassian.net/wiki/download/attachments/1330053125/image-20250708-135449.png?api=v2)
