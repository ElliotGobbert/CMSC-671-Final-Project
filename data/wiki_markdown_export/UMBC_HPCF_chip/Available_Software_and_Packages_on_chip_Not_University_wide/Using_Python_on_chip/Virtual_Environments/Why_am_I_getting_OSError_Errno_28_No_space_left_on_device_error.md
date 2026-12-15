---
page_id: "1129578504"
title: "Why am I getting \"OSError: [Errno 28] No space left on device\" error ?"
breadcrumb: "UMBC HPCF - chip > Available Software and Packages on chip (Not University-wide) > Using Python on chip > Virtual Environments > Why am I getting \"OSError: [Errno 28] No space left on device\" error ?"
updated_at: "2025-04-15T15:17:06.633Z"
version: 3
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1129578504/Why+am+I+getting+OSError+Errno+28+No+space+left+on+device+error"
---

# Why am I getting "OSError: [Errno 28] No space left on device" error ?

## “No space left on device” Error

Pip works by downloading the necessary files for the packages you are installing into the /tmp directory, and then uses those files to install into your Python environment. After the installation finishes, the downloaded files are removed from the temporary directory. However, for larger packages, /tmp can get filled, throwing errors such as `OSError: [Errno 28] No space left on device`. In these cases, you need to specify an alternative temporary directory for the installation of those packages.

`TMPDIR="/umbc/rs/<pi_group>/users/<username>" pip install <package-name>`

This command specifies a TMPDIR to use for the installation, setting this to your user directory in your research volume allows the command to run without running out of space. This solution is applicable for use with Pip and Conda.

Additionally, if you are running into similar issues when installing packages, it could be caused by the hidden python directories (.conda and .local) filling up your home directory. Refer to this page for more information on addressing that error: [What to do if I run out of space in my chip home directory?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1118765095/What+to+do+if+I+run+out+of+space+in+my+chip+home+directory)
