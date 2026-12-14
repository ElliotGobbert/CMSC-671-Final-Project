---
page_id: "1582628865"
title: "Some Basics on chip...."
breadcrumb: "UMBC HPCF - chip > Tutorials > Quick Run Guide: How to run things on chip, with/without parallelism, with different compilers, etc. > Some Basics on chip...."
updated_at: "2026-06-03T02:49:33.816Z"
version: 1
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1582628865/Some+Basics+on+chip...."
---

# Some Basics on chip....

#### **What is command history?**

Itis a feature in command-line interfaces (CLIs) that keeps a record of previously entered commands. This allows users to recall, edit, and re-execute past commands without having to type them again manually.

### **Why didn't someone's job run, or maybe it's on hold or not running at all?**

Sometimes, maybe the issue is not on the systems: Rather, **issues could be**

- **Incorrect command**—The command used may not be correct.
- **Wrong UserID**—Ensure you are using the correct UserID when executing commands.
- **Wrong directory**—Running commands in the wrong directory can prevent file creation or access.
- **Copy command issue**—The `cp` command may not have copied the file correctly. Double-check the source and destination paths. Don’t just copy and paste the command from the websites to the chip; that might change the format and add some extra script or extra character and space that will affect the job running scenario.
- **System overload**—Running jobs multiple times can jam the system and delay output generation. Job gets hold typically for scenarios when other users have permission to use certain jobs, and they are mainly using them all. In that case you have to wait until the system frees up the space.

**Not following instructions** – Relying on only “office hours/others” instead of carefully following the given instructions on the Wiki’s step-by-step guideline can also lead to mistakes. Make sure to check your code and SLURM file carefully for any missing characters or uppercase or lowercase issues, which can also cause issues.

## Some commands on chip:

### **File & Directory Management**

- **Create a directory:** mkdir my\_directory
- **Open a directory:** cd my\_directory
- **Go back to the previous directory:** cd ..
- **List files in a directory:** ls (use ls -l for details)
- **Remove a file:** rm myfile.txt
- **Remove a directory:** rm -r my\_directory (be careful—deletes all contents)

**Job Submission (SLURM-based system on chip)**

- **Submit a job:** sbatch myjob.slurm
- **Check job status:** squeue -u your\_username
- **Cancel a job:** scancel job\_ID

### **File Operations**

- **Open a file (view content in terminal):** cat myfile.txt or Vi then the file name.
- **Open a file with a text editor:**

  - Nano: nano myfile.txt
  - Vim: vim myfile.txt
- **Close a file (Nano or Vim):**

  - Nano: Press Ctrl + X, then Y to save and Enter
  - Vim: Press Esc, then type :wq and press Enter
- **Delete a file:** rm myfile.txt

### **Basic vi/vim Commands:**

- **Open a file:** vi filename.txt
- **Enter Insert Mode (to type/edit):** Press i
- **Save changes and exit:** Press Esc, then type :wq and press Enter
- **Exit without saving:** Press Esc, then type :q! and press Enter
- **Delete a line:** Press Esc, then type dd

**Search for a word:** Press / followed by the word, then Enter
