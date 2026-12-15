---
page_id: "1141899283"
title: "How to change where pip installs packages?"
breadcrumb: "UMBC HPCF - chip > Available Software and Packages on chip (Not University-wide) > Using Python on chip > Virtual Environments > How to change where pip installs packages?"
updated_at: "2025-04-18T17:50:53.948Z"
version: 1
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1141899283/How+to+change+where+pip+installs+packages"
---

# How to change where pip installs packages?

### Install packages to a custom directory temporarily

You can use the `--target` flag with `pip`:

```java
[$USER@chip ~]$ pip install --target=/your/custom/path package-name
```

This installs the package into the specified directory.  
 **Note:** To use the package, you’ll need to add that directory to Python’s path:

```java
[$USER@chip ~]$ python -c "import sys sys.path.insert(0, '/your/custom/path')"
```

Or set the `PYTHONPATH` environment variable in your shell:

```java
[$USER@chip ~]$ export PYTHONPATH=/your/custom/path:$PYTHONPATH
```

We recommend /your/custom/path to be located in the research volume specifically your user directory.

---

### Install packages to a custom directory permanently

You can configure `pip` to always install packages to your custom directory.

#### 1. Create or edit your pip config file:

```java
[$USER@chip ~]$ vi ~/.config/pip/pip.conf
```

#### 2. Add this:

```java
[global] 
target = /your/custom/path
```

#### 3. Set `PYTHONPATH` in your shell or .bashrc :

```java
[$USER@chip ~]$ export PYTHONPATH=/your/custom/path:$PYTHONPATH
```

### .bashrc

Edit your .bashrc by adding `export PYTHONPATH=/your/custom/path:$PYTHONPATH`
