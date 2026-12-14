---
page_id: "1032880207"
title: "Available Software and Packages on chip (Not University-wide)"
breadcrumb: "UMBC HPCF - chip > Available Software and Packages on chip (Not University-wide)"
updated_at: "2026-02-11T14:50:07.706Z"
version: 20
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1032880207/Available+Software+and+Packages+on+chip+Not+University-wide"
---

# Available Software and Packages on chip (Not University-wide)

**Table of Contents:**

- [Available Modules and Versions](#AvailableSoftwareandPackagesonchip(NotUniversity-wide)-AvailableModulesandVersions)

- [Modules](#AvailableSoftwareandPackagesonchip(NotUniversity-wide)-Modules)
  - [More Modules and Available Versions](#AvailableSoftwareandPackagesonchip(NotUniversity-wide)-MoreModulesandAvailableVersions)
  - [All User Modules Grouped By Functionality:](#AvailableSoftwareandPackagesonchip(NotUniversity-wide)-AllUserModulesGroupedByFunctionality:)
    - [Core & Custom Modules:](#AvailableSoftwareandPackagesonchip(NotUniversity-wide)-Core&CustomModules:)
    - [For use on 2018 & 2021 Machines:](#AvailableSoftwareandPackagesonchip(NotUniversity-wide)-Foruseon2018&2021Machines:)
- [Python Virtual Environments](#AvailableSoftwareandPackagesonchip(NotUniversity-wide)-PythonVirtualEnvironments)
- [Back to Main Page](#AvailableSoftwareandPackagesonchip(NotUniversity-wide)-BacktoMainPage)

**Related Articles:**

- [What is the chip module system?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033404435/What+is+the+chip+module+system)
- [Using Python on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033535508/Using+Python+on+chip)
- [Jupyter Notebooks](https://umbc.atlassian.net/wiki/spaces/faq/folder/1348141095)
- [How to use modules](https://umbc.atlassian.net/wiki/spaces/faq/pages/1330053125/How+to+use+modules)
- [Gaussian 16](https://umbc.atlassian.net/wiki/spaces/faq/pages/1382088721/Gaussian+16)
- [Running an LLM using Ollama on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1408335873/Running+an+LLM+using+Ollama+on+chip)
- [SSH Port Forwarding/SSH Tunneling](https://umbc.atlassian.net/wiki/spaces/faq/pages/1412956168/SSH+Port+Forwarding+SSH+Tunneling)
- [Weather Research and Forecasting Model (WRF)](https://umbc.atlassian.net/wiki/spaces/faq/pages/1690402830/Weather+Research+and+Forecasting+Model+WRF)
- [MATLAB on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1851686915/MATLAB+on+chip)

**These modules are available only on Chip; this list does not cover software available university-wide.**

Here's a simplified **table of unique available modules** and their **available versions**, sorted alphabetically by module name.. For each module, only the module name appears once, with a list of all available versions (if applicable). Repeating versions (e.g. Python 3.9.5, 3.9.6, etc.) are collapsed under the module name. This page is a living document. We are constantly updating our resources, and this list should not be considered final or exhaustive.

## Available Modules and Versions

| Module Name | Versions (if applicable) |
| --- | --- |
| Anaconda | 2/2019.10, 3/2024.02-1 |
| Apptainer | 1.3.5, 1.4.0-rc.2 |
| Bison | 3.0.5, 3.3.2, 3.5.3, 3.7.1, 3.7.6, 3.8.2 |
| Boost | 1.77.0, 1.79.0 |
| CMake | 3.17.0, 3.18.4, 3.20.1, 3.21.1 to 3.29.3 |
| EasyBuild | 4.9.4 |
| FFTW | 3.3.10 (multiple toolchains) |
| GCC/GCCcore | 9.3.0, 10.2.0, 10.3.0, 11.2.0, 11.3.0, 12.2.0, 12.3.0, 13.2.0, 13.3.0 |
| HDF5 | 1.10.7, 1.12.1, 1.14.0, 1.14.3 |
| Intel Compilers | 2021.2.0, 2021.4.0, 2022.1.0, 2023.1.0, 2024.2.0 |
| Intel MKL (imkl) | 2021.2.0 to 2024.2.0 |
| Java | 11, 17, 21 |
| Julia | 1.7.3, 1.8.2, 1.9.3, 1.10.4 |
| LLVM | 11.1.0, 12.0.1, 16.0.6 |
| LibTIFF | 4.2.0, 4.3.0, 4.5.0 |
| Libxml2 | 2.9.10, 2.9.13, 2.10.3, 2.11.x, 2.12.7 |
| Lua | 5.4.6 |
| Luajit | — |
| MATLAB | 2023b |
| MPFR | 4.1.0 |
| MPI libraries | OpenMPI, MPICH, MVAPICH2 (multiple versions) |
| Node.js | 14.17.6, 18.17.1, 22.14.0 |
| OpenBLAS | Dynamic/0.3.18 |
| OpenLDAP | — |
| OpenMPI | 4.1.5 (several toolchains and variants) |
| Perl | 5.32.0 to 5.38.2 |
| Python | 3.9.5, 3.9.6, 3.10.4, 3.10.8, 3.11.3, 3.11.5, 3.12.3, 3.12.4 |
| Python Bundle PYPi | 2023.06, 2023.10 |
| Python-YAML | 5.4.1, 6.0.1 |
| Qt5 | 5.15.10 |
| R | 4.2.0 |
| ROOT | 6.24.06 |
| Ruby | 3.0.1 |
| Rust | 1.52.1 to 1.79.0 |
| ScaLAPACK | 2.1.0, 2.2.0 |
| SLURM | 23.11.4 |
| SQLite | 3.35.4 to 3.45.3 |

This is not an exhaustive listing of all modules (since there are hundreds like `lib*`, `gettext`, `lz*`, etc.), just a highlight of major tools and environments commonly loaded in HPC, in scientific computing environments.

You can check available modules in home directory typing “module avail” it will show available module at chip.

```java
[user1@chip ~]$ module avail
------------------------------------------------------------------- Core & Custom Modules -------------------------------------------------------------------
   CMake/3.17.0                           cmjob                                  intel-tbb-oss/ia32/2021.4.0       ollama/0.6.5
   DefaultModules                  (L)    default-environment                    intel-tbb-oss/intel64/2021.4.0    openblas/dynamic/0.3.18
   EasyBuild/4.9.4                        dot                                    iozone/3_492                      openldap
   abinit/10.0.7                          ds9/8.6                                ipmitool/1.8.18                   openmpi/gcc/64/4.1.5
   apptainer/1.3.5                        fftw3/openmpi/gcc/64/3.3.10            lapack/gcc/64/3.10.0              openmpi/mlnx/gcc/64/4.1.5a1
   apptainer/1.4.0-rc.2            (D)    freeipmi/1.6.8                         lua/5.4.6                         openmpi4/gcc/4.1.5
   blacs/openmpi/gcc/64/1.1patch03        gcc/11.2.0                             luajit                            python/3.12.4
   blas/gcc/64/3.10.0                     gcc10/10.4.0                           mariadb-libs                      python3
   bonnie++/2.00a                         gdb/10.2                               module-git                        python39
   boost/1.77.0                           git/2.33.1                      (L)    module-info                       shared                      (L)
   cluster-tools-dell/9.2                 globalarrays/openmpi/gcc/64/5.8        mpich/ge/gcc/64/3.4.2             shared
   cluster-tools/9.2                      hdf5/1.12.1                            mvapich2/gcc/64/2.3.7             slurm/chip-gpu/23.11.4      (L)
   cm-bios-tools                          hdf5_18/1.8.21                         netcdf/gcc/64/gcc/64/4.8.1        texLive/2025
   cm-pmix3/3.1.7                         hpc_tools/hpc_tools                    netperf/2.7.0                     ucx/1.14.1
   cm-pmix4/4.1.3                         hwloc/1.11.11                          nodejs/22.14.0                    wcstools/3.9.7
   cmd                                    hwloc2/2.7.1                           null
-------------------------------------------------------------- For use on 2018 & 2021 Machines --------------------------------------------------------------
   ATK/2.36.0-GCCcore-11.2.0                                Perl/5.32.0-GCCcore-10.2.0                       imkl/2021.2.0-gompi-2021a
   Anaconda2/2019.10                                        Perl/5.32.1-GCCcore-10.3.0-minimal               imkl/2021.2.0-iimpi-2021a
   Anaconda3/2024.02-1                                      Perl/5.32.1-GCCcore-10.3.0                       imkl/2021.4.0
   Autoconf/2.69-GCCcore-9.3.0                              Perl/5.34.0-GCCcore-11.2.0-minimal               imkl/2022.1.0
   Autoconf/2.69-GCCcore-10.2.0                             Perl/5.34.0-GCCcore-11.2.0                       imkl/2022.2.1
   Autoconf/2.71-GCCcore-10.3.0                             Perl/5.34.1-GCCcore-11.3.0                       imkl/2023.1.0
   Autoconf/2.71-GCCcore-11.2.0                             Perl/5.36.0-GCCcore-12.2.0                       imkl/2023.2.0
   Autoconf/2.71-GCCcore-11.3.0                             Perl/5.36.1-GCCcore-12.3.0                       imkl/2024.2.0                           (D)
   Autoconf/2.71-GCCcore-12.2.0                             Perl/5.38.0-GCCcore-13.2.0                       impi/2021.2.0-intel-compilers-2021.2.0
   Autoconf/2.71-GCCcore-12.3.0                             Perl/5.38.0                                      impi/2021.9.0-intel-compilers-2023.1.0
   Autoconf/2.71-GCCcore-13.2.0                             Perl/5.38.2-GCCcore-13.3.0                (D)    impi/2021.13.0-intel-compilers-2024.2.0 (D)
   Autoconf/2.71                                            Pillow/8.3.2-GCCcore-11.2.0                      intel-compilers/2021.2.0
   Autoconf/2.72-GCCcore-13.3.0                   (D)       PyYAML/5.4.1-GCCcore-11.2.0                      intel-compilers/2021.4.0
   Automake/1.16.1-GCCcore-9.3.0                            PyYAML/6.0.1-GCCcore-13.2.0               (D)    intel-compilers/2022.1.0
   Automake/1.16.2-GCCcore-10.2.0                           Python-bundle-PyPI/2023.06-GCCcore-12.3.0        intel-compilers/2023.1.0
   Automake/1.16.3-GCCcore-10.3.0                           Python-bundle-PyPI/2023.10-GCCcore-13.2.0 (D)    intel-compilers/2024.2.0                (D)
   Automake/1.16.4-GCCcore-11.2.0                           Python/3.9.5-GCCcore-10.3.0-bare                 intel/2021a
   Automake/1.16.5-GCCcore-11.3.0                           Python/3.9.5-GCCcore-10.3.0                      intel/2023a
   Automake/1.16.5-GCCcore-12.2.0                           Python/3.9.6-GCCcore-11.2.0-bare                 intel/2024a                             (D)
   Automake/1.16.5-GCCcore-12.3.0                           Python/3.9.6-GCCcore-11.2.0                      intltool/0.51.0-GCCcore-10.3.0
   Automake/1.16.5-GCCcore-13.2.0                           Python/3.10.4-GCCcore-11.3.0-bare                intltool/0.51.0-GCCcore-11.2.0
   Automake/1.16.5-GCCcore-13.3.0                           Python/3.10.8-GCCcore-12.2.0-bare                intltool/0.51.0-GCCcore-12.3.0
   Automake/1.16.5                                (D)       Python/3.10.8-GCCcore-12.2.0                     intltool/0.51.0-GCCcore-13.3.0          (D)
   Autotools/20180311-GCCcore-9.3.0                         Python/3.11.3-GCCcore-12.3.0                     jbigkit/2.1-GCCcore-10.3.0
   Autotools/20200321-GCCcore-10.2.0                        Python/3.11.5-GCCcore-13.2.0                     jbigkit/2.1-GCCcore-11.2.0
   Autotools/20210128-GCCcore-10.3.0                        Python/3.12.3-GCCcore-13.3.0              (D)    jbigkit/2.1-GCCcore-11.3.0
   Autotools/20210726-GCCcore-11.2.0                        Qt5/5.15.10-GCCcore-12.3.0                       jbigkit/2.1-GCCcore-12.3.0              (D)
   Autotools/20220317-GCCcore-11.3.0                        QuantumESPRESSO/7.3.1-intel-2023a                jemalloc/5.2.1-GCCcore-11.2.0
   Autotools/20220317-GCCcore-12.2.0                        R/4.2.0-foss-2021b                               libGLU/9.0.1-GCCcore-10.3.0
   Autotools/20220317-GCCcore-12.3.0                        ROOT/6.24.06-foss-2021b                          libGLU/9.0.2-GCCcore-11.2.0
   Autotools/20220317-GCCcore-13.2.0                        Ruby/3.0.1-GCCcore-11.2.0                        libGLU/9.0.3-GCCcore-12.3.0             (D)
   Autotools/20220317                                       Rust/1.52.1-GCCcore-10.3.0                       libarchive/3.4.3-GCCcore-10.2.0
   Autotools/20231222-GCCcore-13.3.0              (D)       Rust/1.54.0-GCCcore-11.2.0                       libarchive/3.5.1-GCCcore-10.3.0
   BLIS/0.8.1-GCC-11.2.0                                    Rust/1.65.0-GCCcore-11.3.0                       libarchive/3.5.1-GCCcore-11.2.0
   BLIS/0.9.0-GCC-12.3.0                                    Rust/1.65.0-GCCcore-12.2.0                       libarchive/3.6.1-GCCcore-11.3.0
   BLIS/0.9.0-GCC-13.2.0                          (D)       Rust/1.70.0-GCCcore-12.3.0                       libarchive/3.6.1-GCCcore-12.2.0
   Bison/3.0.5                                              Rust/1.73.0-GCCcore-13.2.0                       libarchive/3.6.2-GCCcore-12.3.0
   Bison/3.3.2                                              Rust/1.79.0-GCCcore-13.3.0                (D)    libarchive/3.7.2-GCCcore-13.2.0
   Bison/3.5.3-GCCcore-9.3.0                                SDL2/2.0.20-GCCcore-11.2.0                       libarchive/3.7.4-GCCcore-13.3.0         (D)
   Bison/3.7.1-GCCcore-10.2.0                               SDL2/2.30.6-GCCcore-13.3.0                (D)    libdeflate/1.10-GCCcore-11.3.0
   Bison/3.7.6-GCCcore-10.3.0                               SQLite/3.35.4-GCCcore-10.3.0                     libdeflate/1.18-GCCcore-12.3.0          (D)
   Bison/3.7.6-GCCcore-11.2.0                               SQLite/3.36-GCCcore-11.2.0                       libdrm/2.4.106-GCCcore-10.3.0
   Bison/3.8.2-GCCcore-11.3.0                               SQLite/3.38.3-GCCcore-11.3.0                     libdrm/2.4.107-GCCcore-11.2.0
   Bison/3.8.2-GCCcore-12.2.0                               SQLite/3.39.4-GCCcore-12.2.0                     libdrm/2.4.115-GCCcore-12.3.0           (D)
   Bison/3.8.2-GCCcore-12.3.0                               SQLite/3.42.0-GCCcore-12.3.0                     libepoxy/1.5.8-GCCcore-11.2.0
   Bison/3.8.2-GCCcore-13.2.0                               SQLite/3.43.1-GCCcore-13.2.0                     libev/4.33-GCC-11.2.0
   Bison/3.8.2-GCCcore-13.3.0                               SQLite/3.45.3-GCCcore-13.3.0              (D)    libevent/2.1.12-GCCcore-10.3.0
   Bison/3.8.2                                    (D)       SWIG/4.1.1-GCCcore-12.3.0                        libevent/2.1.12-GCCcore-11.2.0
   Boost/1.77.0-GCC-11.2.0                                  ScaLAPACK/2.1.0-gompi-2021b-fb                   libevent/2.1.12-GCCcore-11.3.0
   Boost/1.79.0-GCC-11.2.0                        (D)       ScaLAPACK/2.2.0-gompi-2023b-fb            (D)    libevent/2.1.12-GCCcore-12.3.0
   Brotli/1.0.9-GCCcore-10.3.0                              SciPy-bundle/2021.10-foss-2021b                  libevent/2.1.12-GCCcore-13.2.0          (D)
   Brotli/1.0.9-GCCcore-11.2.0                              Stata/19                                         libfabric/1.12.1-GCCcore-10.3.0
   Brotli/1.0.9-GCCcore-12.3.0                              Szip/2.1.1-GCCcore-9.3.0                         libfabric/1.13.2-GCCcore-11.2.0
   Brotli/1.1.0-GCCcore-13.3.0                    (D)       Szip/2.1.1-GCCcore-10.2.0                        libfabric/1.15.1-GCCcore-11.3.0
   CFITSIO/3.49-GCCcore-11.2.0                              Szip/2.1.1-GCCcore-10.3.0                        libfabric/1.18.0-GCCcore-12.3.0
   CFITSIO/4.3.0-GCCcore-12.3.0                   (D)       Szip/2.1.1-GCCcore-11.2.0                        libfabric/1.19.0-GCCcore-13.2.0         (D)
   CLHEP/2.4.4.0-GCC-11.2.0                                 Szip/2.1.1-GCCcore-12.2.0                        libffi/3.3-GCCcore-10.3.0
   CMake/3.18.4-GCCcore-10.2.0                              Szip/2.1.1-GCCcore-12.3.0                        libffi/3.4.2-GCCcore-11.2.0
   CMake/3.18.4                                             Szip/2.1.1-GCCcore-13.2.0                 (D)    libffi/3.4.2-GCCcore-11.3.0
   CMake/3.20.1-GCCcore-10.3.0                              Tcl/8.6.11-GCCcore-10.3.0                        libffi/3.4.4-GCCcore-12.2.0
```

---

# Modules

See the main page: [What is the chip module system?](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033404435/What+is+the+chip+module+system)

How to load modules: [How to use modules](https://umbc.atlassian.net/wiki/spaces/faq/pages/1330053125/How+to+use+modules)

## More Modules and Available Versions

| **Module** | **Available Versions** |
| --- | --- |
| **M4** | 1.4.19, 1.4.19-GCCcore-13.3.0 |
| **MATLAB** | 2023b |
| **METIS** | 5.1.0-GCCcore-10.3.0 |
| **MPFR** | 4.1.0-GCCcore-11.2.0 |
| **Mako** | 1.1.4-GCCcore-11.2.0, 1.2.4-GCCcore-12.3.0, 13.2.0 |
| **Mesa** | 21.1.7, 23.1.4, 23.1.9 |
| **Meson** | 0.58.2, 1.1.1, 1.2.3, 1.4.0 |
| **NASM** | 2.15.05, 2.16.01, 2.16.03 |
| **NLopt** | 2.7.0-GCCcore-11.2.0 |
| **NSPR** | 4.35-GCCcore-12.3.0 |
| **NSS** | 3.89.1-GCCcore-12.3.0 |
| **NVHPC** | 22.7-CUDA-11.7.0 |
| **Ninja** | 1.10.2, 1.11.1, 1.12.1 |
| **git** | 2.23.0 to 2.45.1 (nodocs) |
| **git-lfs** | 3.5.1 |
| **glew** | 2.2.0-GCCcore-11.2.0-egl |
| **glib-networking** | 2.72.1-GCCcore-11.2.0 |
| **gompi** | 2021a, 2021b, 2022a, 2023a, 2023b |
| **gperf** | 3.1 (various GCCcore versions) |
| **graphite2** | 1.3.14-GCCcore-12.3.0 |
| **groff** | 1.22.4, 1.23.0 |
| **gzip** | 1.10-GCCcore-11.2.0 |
| **patchelf** | 0.18.0-GCCcore-12.3.0, 13.2.0 |
| **pixman** | 0.40.0, 0.42.2 |
| **pkg-config** | 0.29.2 |
| **pkgconf** | 1.8.0 (multi GCCcore), 1.9.5, 2.0.3, 2.2.0 |
| **poetry** | 1.5.1-GCCcore-12.3.0, 1.6.1-GCCcore-13.2.0 |
| **psutil** | 5.9.4-GCCcore-11.2.0 |
| **pugixml** | 1.12.1-GCCcore-11.2.0 |
| **pybind11** | 2.7.1, 2.11.1 |
| **pytest** | 7.1.3-GCCcore-11.2.0 |
| **re2c** | 3.1-GCCcore-12.3.0 |
| **ruamel.yaml** | 0.18.6-GCCcore-13.2.0 |
| **scikit-build-core** | 0.9.3-GCCcore-13.2.0 |
| **scikit-build** | 0.17.6 (for both 12.3.0 and 13.2.0) |
| **setuptools-rust** | 1.6.0-GCCcore-12.3.0, 1.8.0-GCCcore-13.2.0 |

---

## All User Modules Grouped By Functionality:

### Core & Custom Modules:

- **CMake**: 3.17.0
- **EasyBuild**: 4.9.4
- **git**: 2.33.1

- **blas/gcc/64**: 3.10.0
- **blacs/openmpi/gcc/64**: 1.1patch03
- **boost**: 1.77.0
- **fftw3/openmpi/gcc/64**: 3.3.10
- **gcc**: 11.2.0
- **gcc10**: 10.4.0
- **globalarrays/openmpi/gcc/64**: 5.8
- **hdf5**: 1.12.1
- **hdf5\_18**: 1.8.21
- **intel-tbb-oss/intel64**: 2021.4.0 (L)
- **intel-tbb-oss/ia32**: 2021.4.0
- **lapack/gcc/64**: 3.10.0 (L)
- **mpich/ge/gcc/64**: 3.4.2
- **mvapich2/gcc/64**: 2.3.7
- **netcdf/gcc/64/gcc/64**: 4.8.1
- **openblas/dynamic**: 0.3.18
- **openmpi/gcc/64**: 4.1.5
- **openmpi/mlnx/gcc/64**: 4.1.5a1
- **openmpi4/gcc**: 4.1.5

- **lua**: 5.4.6
- **luajit**
- **nodejs**: 22.14.0
- **python3**
- **python39**
- **python**: 3.12.4

- **bonnie++**: 2.00a
- **dot**
- **gdb**: 10.2
- **hpc\_tools/hpc\_tools**
- **iozone**: 3\_492
- **mariadb-libs**
- **netperf**: 2.7.0
- **null**
- **ollama**: 0.6.5
- **shared**
- **texLive**: 2025
- **wcstools**: 3.9.7

### For use on 2018 & 2021 Machines:

- **binutils**: 2.31.1, 2.32, 2.34-GCCcore-9.3.0, 2.34, 2.35-GCCcore-10.2.0, 2.35, 2.36.1-GCCcore-10.3.0, 2.36.1, 2.37-GCCcore-11.2.0, 2.37, 2.38-GCCcore-11.3.0, 2.38, 2.39-GCCcore-12.2.0, 2.39, 2.40-GCCcore-12.3.0, 2.40-GCCcore-13.2.0, 2.40, 2.42-GCCcore-13.3.0 (L), 2.42 (D)
- **GCC**: 10.3.0, 11.2.0, 11.3.0, 12.2.0, 12.3.0, 13.2.0 (D)
- **GCCcore**: 9.3.0, 10.2.0, 10.3.0, 11.2.0, 11.3.0, 12.2.0, 12.3.0, 13.2.0, 13.3.0 (L,D)
- **intel-compilers**: 2021.2.0, 2021.4.0, 2022.1.0, 2023.1.0, 2024.2.0 (L,D)
- **intel**: 2021a, 2023a, 2024a (L,D)
- **make**: 4.3-GCCcore-11.2.0, 4.3-GCCcore-11.3.0, 4.4.1-GCCcore-12.3.0, 4.4.1-GCCcore-13.2.0 (D)
- **pkg-config**: 0.29.2-GCCcore-10.3.0, 0.29.2-GCCcore-11.2.0 (D)
- **pkgconf**: 1.8.0-GCCcore-11.2.0, 1.8.0-GCCcore-11.3.0, 1.8.0, 1.9.3-GCCcore-12.2.0, 1.9.5-GCCcore-12.3.0, 2.0.3-GCCcore-13.2.0, 2.2.0-GCCcore-13.3.0 (D)
- **zlib**: 1.2.11-GCCcore-9.3.0, 1.2.11-GCCcore-10.2.0, 1.2.11-GCCcore-10.3.0, 1.2.11-GCCcore-11.2.0, 1.2.11, 1.2.12-GCCcore-11.3.0, 1.2.12-GCCcore-12.2.0, 1.2.12, 1.2.13-GCCcore-12.3.0, 1.2.13-GCCcore-13.2.0, 1.2.13, 1.3.1-GCCcore-13.3.0 (L), 1.3.1 (D)
- **bzip2**: 1.0.8-GCCcore-9.3.0, 1.0.8-GCCcore-10.2.0, 1.0.8-GCCcore-10.3.0, 1.0.8-GCCcore-11.2.0, 1.0.8-GCCcore-11.3.0, 1.0.8-GCCcore-12.2.0, 1.0.8-GCCcore-12.3.0, 1.0.8-GCCcore-13.2.0, 1.0.8-GCCcore-13.3.0 (D)
- **lz4**: 1.9.3-GCCcore-10.3.0, 1.9.3-GCCcore-11.2.0, 1.9.3-GCCcore-11.3.0, 1.9.4-GCCcore-12.3.0, 1.9.4-GCCcore-13.2.0 (D)
- **gzip**: 1.10-GCCcore-10.3.0, 1.10-GCCcore-11.2.0, 1.12-GCCcore-11.3.0, 1.12-GCCcore-12.3.0, 1.13-GCCcore-13.2.0 (D)
- **zstd**: 1.4.9-GCCcore-10.3.0, 1.5.0-GCCcore-11.2.0, 1.5.2-GCCcore-11.3.0, 1.5.5-GCCcore-12.3.0, 1.5.5-GCCcore-13.2.0 (D)

- **Autoconf**: 2.69-GCCcore-9.3.0, 2.69-GCCcore-10.2.0, 2.71-GCCcore-10.3.0, 2.71-GCCcore-11.2.0, 2.71-GCCcore-11.3.0, 2.71-GCCcore-12.2.0, 2.71-GCCcore-12.3.0, 2.71-GCCcore-13.2.0, 2.71, 2.72-GCCcore-13.3.0 (D)
- **Automake**: 1.16.1-GCCcore-9.3.0, 1.16.2-GCCcore-10.2.0, 1.16.3-GCCcore-10.3.0, 1.16.4-GCCcore-11.2.0, 1.16.5-GCCcore-11.3.0, 1.16.5-GCCcore-12.2.0, 1.16.5-GCCcore-12.3.0, 1.16.5-GCCcore-13.2.0, 1.16.5-GCCcore-13.3.0, 1.16.5 (D)
- **Autotools**: 20180311-GCCcore-9.3.0, 20200321-GCCcore-10.2.0, 20210128-GCCcore-10.3.0, 20210726-GCCcore-11.2.0, 20220317-GCCcore-11.3.0, 20220317-GCCcore-12.2.0, 20220317-GCCcore-12.3.0, 20220317-GCCcore-13.2.0, 20220317, 20231222-GCCcore-13.3.0 (D)
- **Bison**: 3.0.5, 3.3.2, 3.5.3-GCCcore-9.3.0, 3.7.1-GCCcore-10.2.0, 3.7.6-GCCcore-10.3.0, 3.7.6-GCCcore-11.2.0, 3.8.2-GCCcore-11.3.0, 3.8.2-GCCcore-12.2.0, 3.8.2-GCCcore-12.3.0, 3.8.2-GCCcore-13.2.0, 3.8.2-GCCcore-13.3.0, 3.8.2 (D)
- **CMake**: 3.18.4-GCCcore-10.2.0, 3.18.4, 3.20.1-GCCcore-10.3.0, 3.21.1-GCCcore-11.2.0, 3.22.1-GCCcore-11.2.0, 3.23.1-GCCcore-11.3.0, 3.24.3-GCCcore-12.2.0, 3.26.3-GCCcore-12.3.0, 3.27.6-GCCcore-13.2.0, 3.29.3-GCCcore-13.3.0
- **flex**: 2.6.4-GCCcore-9.3.0, 2.6.4-GCCcore-10.2.0, 2.6.4-GCCcore-10.3.0, 2.6.4-GCCcore-11.2.0, 2.6.4-GCCcore-11.3.0, 2.6.4-GCCcore-12.2.0, 2.6.4-GCCcore-12.3.0, 2.6.4-GCCcore-13.2.0, 2.6.4-GCCcore-13.3.0, 2.6.4 (D)
- **git**: 2.23.0-GCCcore-9.3.0-nodocs, 2.28.0-GCCcore-10.2.0-nodocs, 2.32.0-GCCcore-10.3.0-nodocs, 2.33.1-GCCcore-11.2.0-nodocs, 2.38.1-GCCcore-12.2.0-nodocs, 2.41.0-GCCcore-12.3.0-nodocs, 2.42.0-GCCcore-13.2.0, 2.45.1-GCCcore-13.3.0
- **git-lfs**: 3.5.1
- **gperf**: 3.1-GCCcore-10.3.0, 3.1-GCCcore-11.2.0, 3.1-GCCcore-12.3.0, 3.1-GCCcore-13.3.0 (D)
- **help2man**: 1.47.12-GCCcore-9.3.0, 1.47.16-GCCcore-10.2.0, 1.48.3-GCCcore-10.3.0, 1.48.3-GCCcore-11.2.0, 1.49.2-GCCcore-11.3.0, 1.49.2-GCCcore-12.2.0, 1.49.3-GCCcore-12.3.0, 1.49.3-GCCcore-13.2.0, 1.49.3-GCCcore-13.3.0 (D)
- **LLVM**: 11.1.0-GCCcore-10.3.0, 12.0.1-GCCcore-11.2.0, 16.0.6-GCCcore-12.3.0 (D)
- **makeinfo**: 6.7-GCCcore-9.3.0-minimal, 6.7-GCCcore-10.2.0-minimal, 6.7-GCCcore-10.3.0-minimal (D)
- **Meson**: 0.58.0-GCCcore-10.3.0, 0.58.2-GCCcore-11.2.0, 1.1.1-GCCcore-12.3.0, 1.2.3-GCCcore-13.2.0, 1.4.0-GCCcore-13.3.0 (D)
- **meson-python**: 0.15.0-GCCcore-13.2.0
- **NASM**: 2.14.02-GCCcore-9.3.0, 2.15.05-GCCcore-10.2.0, 2.15.05-GCCcore-10.3.0, 2.15.05-GCCcore-11.2.0, 2.15.05-GCCcore-11.3.0, 2.15.05-GCCcore-12.2.0, 2.16.01-GCCcore-12.3.0, 2.16.01-GCCcore-13.2.0, 2.16.03-GCCcore-13.3.0 (D)
- **Ninja**: 1.10.2-GCCcore-10.3.0, 1.10.2-GCCcore-11.2.0, 1.11.1-GCCcore-12.3.0, 1.11.1-GCCcore-13.2.0, 1.12.1-GCCcore-13.3.0 (D)
- **patchelf**: 0.18.0-GCCcore-12.3.0, 0.18.0-GCCcore-13.2.0, 0.18.0-GCCcore-13.3.0 (D)
- **re2c**: 3.1-GCCcore-12.3.0
- **scikit-build**: 0.17.6-GCCcore-12.3.0, 0.17.6-GCCcore-13.2.0 (D)
- **scikit-build-core**: 0.9.3-GCCcore-13.2.0
- **setuptools-rust**: 1.6.0-GCCcore-12.3.0, 1.8.0-GCCcore-13.2.0 (D)
- **SWIG**: 4.1.1-GCCcore-12.3.0

- **BLIS**: 0.8.1-GCC-11.2.0, 0.9.0-GCC-12.3.0, 0.9.0-GCC-13.2.0 (D)
- **Boost**: 1.77.0-GCC-11.2.0, 1.79.0-GCC-11.2.0 (D)
- **CFITSIO**: 3.49-GCCcore-11.2.0, 4.3.0-GCCcore-12.3.0 (D)
- **CLHEP**: 2.4.4.0-GCC-11.2.0
- **Eigen**: 3.3.9-GCCcore-11.2.0, 3.4.0-GCCcore-11.2.0, 3.4.0-GCCcore-12.3.0, 3.4.0-GCCcore-13.2.0 (D)
- **ELPA**: 2023.05.001-intel-2023a
- **FFTW**: 3.3.10-GCC-12.3.0, 3.3.10-GCC-13.2.0, 3.3.10-gompi-2021b (D)
- **FFTW.MPI**: 3.3.10-gompi-2023a, 3.3.10-gompi-2023b (D)
- **FlexiBLAS**: 3.0.4-GCC-11.2.0, 3.3.1-GCC-12.3.0, 3.3.1-GCC-13.2.0 (D)
- **GSL**: 2.7-GCC-11.2.0, 2.7-GCC-12.2.0, 2.7-GCC-12.3.0, 2.7-GCC-13.2.0 (D)
- **HDF**: 4.2.15-GCCcore-10.2.0, 4.2.15-GCCcore-11.2.0, 4.2.15-GCCcore-12.2.0, 4.2.16-GCCcore-12.3.0, 4.2.16-2-GCCcore-12.3.0, 4.2.16-2-GCCcore-13.2.0 (D)
- **HDF5**: 1.10.7-iimpi-2021a, 1.12.1-gompi-2021b, 1.14.0-iimpi-2023a, 1.14.3-gompi-2023b (D)
- **imkl-FFTW**: 2023.1.0-iimpi-2023a, 2024.2.0-iimpi-2024a (L,D)
- **imkl**: 2021.2.0-gompi-2021a, 2021.2.0-iimpi-2021a, 2021.4.0, 2022.1.0, 2022.2.1, 2023.1.0, 2023.2.0, 2024.2.0 (L,D)
- **impi**: 2021.2.0-intel-compilers-2021.2.0, 2021.9.0-intel-compilers-2023.1.0, 2021.13.0-intel-compilers-2024.2.0 (L,D)
- **libxc**: 5.1.5-intel-compilers-2021.2.0, 5.1.6-GCC-11.2.0, 5.2.3-GCC-11.3.0, 5.2.3-intel-compilers-2022.1.0, 6.2.2-intel-compilers-2023.1.0 (D)
- **METIS**: 5.1.0-GCCcore-10.3.0, 5.1.0-GCCcore-11.3.0 (D)
- **MPFR**: 4.1.0-GCCcore-11.2.0
- **netCDF**: 4.8.1-gompi-2021b, 4.9.2-gompi-2023b, 4.9.2-iimpi-2023a (D)
- **netCDF-Fortran**: 4.6.1-gompi-2023b, 4.6.1-iimpi-2023a (D)
- **NLopt**: 2.7.0-GCCcore-11.2.0
- **numactl**: 2.0.14-GCCcore-10.3.0, 2.0.14-GCCcore-11.2.0, 2.0.14-GCCcore-11.3.0, 2.0.16-GCCcore-12.3.0, 2.0.16-GCCcore-13.2.0, 2.0.18-GCCcore-13.3.0 (L,D)
- **OpenBLAS**: 0.3.18-GCC-11.2.0, 0.3.20-GCC-11.3.0-int8, 0.3.23-GCC-12.3.0, 0.3.24-GCC-13.2.0 (D)
- **OpenMPI**: 4.1.1-GCC-10.3.0, 4.1.1-GCC-11.2.0, 4.1.4-GCC-11.3.0, 4.1.5-GCC-12.3.0, 4.1.6-GCC-13.2.0 (D)
- **ParMETIS**: 4.0.3-iimpi-2021a
- **PMIx**: 3.2.3-GCCcore-10.3.0, 4.1.0-GCCcore-11.2.0, 4.1.2-GCCcore-11.3.0, 4.2.4-GCCcore-12.3.0, 4.2.6-GCCcore-13.2.0 (D)
- **PROJ**: 8.1.0-GCCcore-11.2.0
- **ScaLAPACK**: 2.1.0-gompi-2021b-fb, 2.2.0-gompi-2023b-fb (D)
- **SciPy-bundle**: 2021.10-foss-2021b
- **Szip**: 2.1.1-GCCcore-9.3.0, 2.1.1-GCCcore-10.2.0, 2.1.1-GCCcore-10.3.0, 2.1.1-GCCcore-11.2.0, 2.1.1-GCCcore-12.2.0, 2.1.1-GCCcore-12.3.0, 2.1.1-GCCcore-13.2.0 (D)
- **UCC**: 1.0.0-GCCcore-11.3.0, 1.2.0-GCCcore-12.3.0, 1.2.0-GCCcore-13.2.0 (D)
- **UCX**: 1.10.0-GCCcore-10.3.0, 1.11.2-GCCcore-11.2.0, 1.12.1-GCCcore-11.3.0, 1.14.1-GCCcore-12.3.0, 1.15.0-GCCcore-13.2.0, 1.16.0-GCCcore-13.3.0 (L,D)
- **UDUNITS**: 2.2.28-GCCcore-11.2.0

- **Anaconda2**: 2019.10
- **Anaconda3**: 2024.02-1
- **Go**: 1.22.1
- **Java**: 11.0.20 (11), 17.0.6 (17), 21.0.2 (D:21)
- **Julia**: 1.7.3-linux-x86\_64, 1.8.2-linux-x86\_64, 1.9.3-linux-x86\_64, 1.10.4-linux-x86\_64 (D)
- **Perl**: 5.30.2-GCCcore-9.3.0-minimal, 5.30.2-GCCcore-9.3.0, 5.32.0-GCCcore-10.2.0-minimal, 5.32.0-GCCcore-10.2.0, 5.32.1-GCCcore-10.3.0-minimal, 5.32.1-GCCcore-10.3.0, 5.34.0-GCCcore-11.2.0-minimal, 5.34.0-GCCcore-11.2.0, 5.34.1-GCCcore-11.3.0, 5.36.0-GCCcore-12.2.0, 5.36.1-GCCcore-12.3.0, 5.38.0-GCCcore-13.2.0, 5.38.0, 5.38.2-GCCcore-13.3.0 (D)
- **Perl-bundle-CPAN**: 5.36.1-GCCcore-12.3.0, 5.38.2-GCCcore-13.3.0 (D)
- **Pillow**: 8.3.2-GCCcore-11.2.0
- **poetry**: 1.5.1-GCCcore-12.3.0, 1.6.1-GCCcore-13.2.0 (D)
- **Python**: 3.9.5-GCCcore-10.3.0-bare, 3.9.5-GCCcore-10.3.0, 3.9.6-GCCcore-11.2.0-bare, 3.9.6-GCCcore-11.2.0, 3.10.4-GCCcore-11.3.0-bare, 3.10.8-GCCcore-12.2.0-bare, 3.10.8-GCCcore-12.2.0, 3.11.3-GCCcore-12.3.0, 3.11.5-GCCcore-13.2.0, 3.12.3-GCCcore-13.3.0 (D)
- **Python-bundle-PyPI**: 2023.06-GCCcore-12.3.0, 2023.10-GCCcore-13.2.0 (D)
- **PyYAML**: 5.4.1-GCCcore-11.2.0, 6.0.1-GCCcore-13.2.0 (D)
- **pytest**: 7.1.3-GCCcore-11.2.0
- **Ruby**: 3.0.1-GCCcore-11.2.0
- **Rust**: 1.52.1-GCCcore-10.3.0, 1.54.0-GCCcore-11.2.0, 1.65.0-GCCcore-11.3.0, 1.65.0-GCCcore-12.2.0, 1.70.0-GCCcore-12.3.0, 1.73.0-GCCcore-13.2.0, 1.79.0-GCCcore-13.3.0 (D)
- **Tcl**: 8.6.11-GCCcore-10.3.0, 8.6.11-GCCcore-11.2.0, 8.6.12-GCCcore-11.3.0, 8.6.12-GCCcore-12.2.0, 8.6.13-GCCcore-12.3.0, 8.6.13-GCCcore-13.2.0, 8.6.14-GCCcore-13.3.0 (D)
- **Tk**: 8.6.11-GCCcore-11.2.0
- **virtualenv**: 20.23.1-GCCcore-12.3.0, 20.24.6-GCCcore-13.2.0 (D)

- **cairo**: 1.16.0-GCCcore-10.3.0, 1.16.0-GCCcore-11.2.0, 1.17.8-GCCcore-12.3.0 (D)
- **dbus-glib**: 0.112-GCCcore-11.2.0
- **FFmpeg**: 7.0.2-GCCcore-13.3.0
- **fontconfig**: 2.13.93-GCCcore-10.3.0, 2.13.94-GCCcore-11.2.0, 2.14.2-GCCcore-12.3.0, 2.15.0-GCCcore-13.3.0 (D)
- **freeglut**: 3.2.1-GCCcore-11.2.0, 3.4.0-GCCcore-12.3.0 (D)
- **freetype**: 2.10.4-GCCcore-10.3.0, 2.11.0-GCCcore-11.2.0, 2.13.0-GCCcore-12.3.0, 2.13.2-GCCcore-13.3.0 (D)
- **Gdk-Pixbuf**: 2.42.6-GCCcore-11.2.0
- **Ghostscript**: 9.54.0-GCCcore-11.2.0
- **giflib**: 5.2.1-GCCcore-11.2.0
- **GL2PS**: 1.4.2-GCCcore-11.2.0, 1.4.2-GCCcore-12.3.0 (D)
- **glew**: 2.2.0-GCCcore-11.2.0-egl
- **HarfBuzz**: 2.8.1-GCCcore-10.3.0, 2.8.2-GCCcore-11.2.0, 5.3.1-GCCcore-12.3.0 (D)
- **ImageMagick**: 7.1.0-4-GCCcore-11.2.0
- **JasPer**: 2.0.33-GCCcore-11.2.0, 4.0.0-GCCcore-12.3.0 (D)
- **jbigkit**: 2.1-GCCcore-10.3.0, 2.1-GCCcore-11.2.0, 2.1-GCCcore-11.3.0, 2.1-GCCcore-12.3.0 (D)
- **libGLU**: 9.0.1-GCCcore-10.3.0, 9.0.2-GCCcore-11.2.0, 9.0.3-GCCcore-12.3.0 (D)
- **libglvnd**: 1.3.3-GCCcore-10.3.0, 1.3.3-GCCcore-11.2.0, 1.6.0-GCCcore-12.3.0 (D)
- **libjpeg-turbo**: 2.0.5-GCCcore-10.2.0, 2.0.6-GCCcore-10.3.0, 2.0.6-GCCcore-11.2.0, 2.1.3-GCCcore-11.3.0, 2.1.4-GCCcore-12.2.0, 2.1.5.1-GCCcore-12.3.0, 3.0.1-GCCcore-13.2.0 (D)
- **LittleCMS**: 2.12-GCCcore-11.2.0, 2.15-GCCcore-12.3.0 (D)
- **Mesa**: 21.1.1-GCCcore-10.3.0, 21.1.7-GCCcore-11.2.0, 23.1.4-GCCcore-12.3.0 (D)
- **motif**: 2.3.8-GCCcore-11.2.0
- **OpenJPEG**: 2.4.0-GCCcore-11.2.0
- **pixman**: 0.40.0-GCCcore-10.3.0, 0.40.0-GCCcore-11.2.0, 0.42.2-GCCcore-12.3.0 (D)
- **Qt5**: 5.15.10-GCCcore-12.3.0
- **SDL2**: 2.0.20-GCCcore-11.2.0, 2.30.6-GCCcore-13.3.0 (D)
- **Wayland**: 1.21.0-GCCcore-11.2.0, 1.22.0-GCCcore-12.3.0 (D)
- **Waylandpp**: 1.0.0-GCCcore-11.2.0
- **WebKitGTK+**: 2.37.1-GCC-11.2.0
- **wxPython**: 4.2.0-foss-2021b
- **wxWidgets**: 3.2.0-GCC-11.2.0
- **x264**: 20240513-GCCcore-13.3.0
- **x265**: 3.6-GCCcore-13.3.0
- **X11**: 20210518-GCCcore-10.3.0, 20210802-GCCcore-11.2.0, 20230603-GCCcore-12.3.0, 20240607-GCCcore-13.3.0 (D)
- **xpdf**: 4.04-GCCcore-12.3.0
- **xorg-macros**: 1.19.3-GCCcore-10.3.0, 1.19.3-GCCcore-11.2.0, 1.19.3-GCCcore-11.3.0, 1.20.0-GCCcore-12.3.0, 1.20.0-GCCcore-13.2.0, 1.20.1-GCCcore-13.3.0 (D)
- **Xvfb**: 1.20.13-GCCcore-11.2.0

- **CheMPS2**: 1.8.11-foss-2021b
- **GAMESS-US**: 20230930-R2-intel-compilers-2022.1.0
- **GDAL**: 3.3.2-foss-2021b
- **Geant4**: 10.7.1-GCC-11.2.0
- **GEOS**: 3.9.1-GCC-11.2.0
- **GRASS**: 8.2.0-foss-2021b
- **libgeotiff**: 1.7.0-GCCcore-11.2.0
- **libspatialite**: 5.0.1-GCC-11.2.0
- **MPI4PY**: 3.1.5-gompi-2023b
- **PROJ**: 8.1.0-GCCcore-11.2.0
- **PSI4**: 1.7-foss-2021b
- **QuantumESPRESSO**: 7.3.1-intel-2023a
- **R**: 4.2.0-foss-2021b
- **ROOT**: 6.24.06-foss-2021b
- **Stata**: 19

- **ATK**: 2.36.0-GCCcore-11.2.0
- **Brotli**: 1.0.9-GCCcore-10.3.0, 1.0.9-GCCcore-11.2.0, 1.0.9-GCCcore-12.3.0, 1.1.0-GCCcore-13.3.0 (D)
- **c-ares**: 1.18.1-GCCcore-11.2.0
- **Catch2**: 2.13.9-GCCcore-12.3.0, 2.13.9-GCCcore-13.2.0 (D)
- **cffi**: 1.15.1-GCCcore-12.3.0, 1.15.1-GCCcore-13.2.0 (D)
- **cryptography**: 41.0.1-GCCcore-12.3.0, 41.0.5-GCCcore-13.2.0 (D)
- **cURL**: 7.69.1-GCCcore-9.3.0, 7.72.0-GCCcore-10.2.0, 7.76.0-GCCcore-10.3.0, 7.78.0-GCCcore-11.2.0, 7.83.0-GCCcore-11.3.0, 7.86.0-GCCcore-12.2.0, 8.0.1-GCCcore-12.3.0, 8.3.0-GCCcore-13.2.0, 8.7.1-GCCcore-13.3.0 (D)
- **DB**: 18.1.32-GCCcore-9.3.0, 18.1.40-GCCcore-10.2.0, 18.1.40-GCCcore-10.3.0, 18.1.40-GCCcore-11.2.0, 18.1.40-GCCcore-11.3.0, 18.1.40-GCCcore-12.2.0 (D)
- **DBus**: 1.13.18-GCCcore-11.2.0, 1.15.4-GCCcore-12.3.0 (D)
- **double-conversion**: 3.3.0-GCCcore-12.3.0
- **elfutils**: 0.189-GCCcore-12.3.0
- **enchant-2**: 2.3.3-GCCcore-11.2.0
- **expat**: 2.2.9-GCCcore-9.3.0, 2.2.9-GCCcore-10.2.0, 2.2.9-GCCcore-10.3.0, 2.4.1-GCCcore-11.2.0, 2.4.8-GCCcore-11.3.0, 2.4.9-GCCcore-12.2.0, 2.5.0-GCCcore-12.3.0, 2.5.0-GCCcore-13.2.0, 2.6.2-GCCcore-13.3.0 (D)
- **ffnvcodec**: 12.2.72.0
- **FLAC**: 1.3.3-GCCcore-11.2.0
- **FreeXL**: 1.0.6-GCCcore-11.2.0
- **FriBidi**: 1.0.10-GCCcore-11.2.0, 1.0.12-GCCcore-12.3.0, 1.0.15-GCCcore-13.3.0 (D)
- **gc**: 8.2.0-GCCcore-11.2.0
- **GConf**: 3.2.6-GCCcore-11.2.0
- **gettext**: 0.20.1-GCCcore-9.3.0, 0.20.1, 0.21-GCCcore-10.2.0, 0.21-GCCcore-10.3.0, 0.21-GCCcore-11.2.0, 0.21, 0.21.1-GCCcore-12.2.0, 0.21.1-GCCcore-12.3.0, 0.21.1, 0.22-GCCcore-13.2.0, 0.22, 0.22.5-GCCcore-13.3.0, 0.22.5 (D)
- **GI-DocGen**: 2023.3-GCCcore-12.3.0
- **GLib**: 2.68.2-GCCcore-10.3.0, 2.69.1-GCCcore-11.2.0, 2.77.1-GCCcore-12.3.0 (D)
- **glib-networking**: 2.72.1-GCCcore-11.2.0
- **GMP**: 6.2.0-GCCcore-10.2.0, 6.2.1-GCCcore-10.3.0, 6.2.1-GCCcore-11.2.0, 6.2.1-GCCcore-12.2.0, 6.2.1-GCCcore-12.3.0 (D)
- **GnuTLS**: 3.7.3-GCCcore-11.2.0
- **GObject-Introspection**: 1.68.0-GCCcore-10.3.0, 1.68.0-GCCcore-11.2.0, 1.76.1-GCCcore-12.3.0 (D)
- **Grace**: 5.1.25-foss-2021b
- **graphite2**: 1.3.14-GCCcore-10.3.0, 1.3.14-GCCcore-12.3.0 (D)
- **groff**: 1.22.4-GCCcore-9.3.0, 1.22.4-GCCcore-10.2.0, 1.22.4-GCCcore-10.3.0, 1.22.4-GCCcore-11.2.0, 1.22.4-GCCcore-11.3.0, 1.22.4-GCCcore-12.2.0, 1.22.4-GCCcore-12.3.0, 1.23.0-GCCcore-13.3.0 (D)
- **Guile**: 3.0.7-GCCcore-11.2.0
- **hatchling**: 1.18.0-GCCcore-12.3.0, 1.18.0-GCCcore-13.2.0 (D)
- **hiredis**: 1.0.2-GCCcore-11.2.0
- **hypothesis**: 6.14.6-GCCcore-11.2.0, 6.82.0-GCCcore-12.3.0, 6.90.0-GCCcore-13.2.0 (D)
- **ICU**: 69.1-GCCcore-10.3.0, 69.1-GCCcore-11.2.0, 73.2-GCCcore-12.3.0 (D)
- **intltool**: 0.51.0-GCCcore-10.3.0, 0.51.0-GCCcore-11.2.0, 0.51.0-GCCcore-12.3.0, 0.51.0-GCCcore-13.3.0 (D)
- **ITSTool**: 2.0.7-GCCcore-12.3.0
- **Jansson**: 2.13.1-GCC-11.2.0
- **jemalloc**: 5.2.1-GCCcore-11.2.0
- **LAME**: 3.100-GCCcore-13.3.0
- **libarchive**: 3.4.3-GCCcore-10.2.0, 3.5.1-GCCcore-10.3.0, 3.5.1-GCCcore-11.2.0, 3.6.1-GCCcore-11.3.0, 3.6.1-GCCcore-12.2.0, 3.6.2-GCCcore-12.3.0, 3.7.2-GCCcore-13.2.0, 3.7.4-GCCcore-13.3.0 (D)
- **libdeflate**: 1.10-GCCcore-11.3.0, 1.18-GCCcore-12.3.0 (D)
- **libdrm**: 2.4.106-GCCcore-10.3.0, 2.4.107-GCCcore-11.2.0, 2.4.115-GCCcore-12.3.0 (D)
- **libepoxy**: 1.5.8-GCCcore-11.2.0
- **libev**: 4.33-GCC-11.2.0
- **libevent**: 2.1.12-GCCcore-10.3.0, 2.1.12-GCCcore-11.2.0, 2.1.12-GCCcore-11.3.0, 2.1.12-GCCcore-12.3.0, 2.1.12-GCCcore-13.2.0 (D)
- **libfabric**: 1.12.1-GCCcore-10.3.0, 1.13.2-GCCcore-11.2.0, 1.15.1-GCCcore-11.3.0, 1.18.0-GCCcore-12.3.0, 1.19.0-GCCcore-13.2.0 (D)
- **libffi**: 3.3-GCCcore-10.3.0, 3.4.2-GCCcore-11.2.0, 3.4.2-GCCcore-11.3.0, 3.4.4-GCCcore-12.2.0, 3.4.4-GCCcore-12.3.0, 3.4.4-GCCcore-13.2.0, 3.4.5-GCCcore-13.3.0 (D)
- **libgcrypt**: 1.9.3-GCCcore-11.2.0
- **libgit2**: 1.1.1-GCCcore-11.2.0
- **libgpg-error**: 1.42-GCCcore-11.2.0
- **libiconv**: 1.16-GCCcore-10.3.0, 1.16-GCCcore-11.2.0, 1.17-GCCcore-11.3.0, 1.17-GCCcore-12.3.0, 1.17-GCCcore-13.2.0, 1.17-GCCcore-13.3.0 (D)
- **libidn2**: 2.3.2-GCCcore-11.2.0
- **libogg**: 1.3.5-GCCcore-11.2.0
- **libpciaccess**: 0.16-GCCcore-10.3.0, 0.16-GCCcore-11.2.0, 0.16-GCCcore-11.3.0, 0.17-GCCcore-12.3.0, 0.17-GCCcore-13.2.0, 0.18.1-GCCcore-13.3.0 (D)
- **libpng**: 1.6.37-GCCcore-10.3.0, 1.6.37-GCCcore-11.2.0, 1.6.37-GCCcore-11.3.0, 1.6.39-GCCcore-12.3.0, 1.6.43-GCCcore-13.3.0 (D)
- **libpsl**: 0.21.1-GCCcore-11.2.0
- **libreadline**: 8.0-GCCcore-9.3.0, 8.0-GCCcore-10.2.0, 8.1-GCCcore-10.3.0, 8.1-GCCcore-11.2.0, 8.1.2-GCCcore-11.3.0, 8.2-GCCcore-12.2.0, 8.2-GCCcore-12.3.0, 8.2-GCCcore-13.2.0, 8.2-GCCcore-13.3.0 (D)
- **libsndfile**: 1.0.31-GCCcore-11.2.0
- **LibSoup**: 3.0.7-GCC-11.2.0
- **libtasn1**: 4.18.0-GCCcore-11.2.0
- **LibTIFF**: 4.2.0-GCCcore-10.3.0, 4.3.0-GCCcore-11.2.0, 4.3.0-GCCcore-11.3.0, 4.5.0-GCCcore-12.3.0 (D)
- **libtirpc**: 1.2.6-GCCcore-9.3.0, 1.3.1-GCCcore-10.2.0, 1.3.2-GCCcore-11.2.0, 1.3.3-GCCcore-12.2.0, 1.3.3-GCCcore-12.3.0, 1.3.4-GCCcore-13.2.0 (D)
- **libtool**: 2.4.6-GCCcore-9.3.0, 2.4.6-GCCcore-10.2.0, 2.4.6-GCCcore-10.3.0, 2.4.6-GCCcore-11.2.0, 2.4.7-GCCcore-11.3.0, 2.4.7-GCCcore-12.2.0, 2.4.7-GCCcore-12.3.0, 2.4.7-GCCcore-13.2.0, 2.4.7-GCCcore-13.3.0, 2.4.7 (D)
- **libunistring**: 1.0-GCCcore-11.2.0
- **libunwind**: 1.4.0-GCCcore-10.3.0, 1.5.0-GCCcore-11.2.0, 1.6.2-GCCcore-12.3.0 (D)
- **libxml2**: 2.9.10-GCCcore-9.3.0, 2.9.10-GCCcore-10.2.0, 2.9.10-GCCcore-10.3.0, 2.9.10-GCCcore-11.2.0, 2.9.13-GCCcore-11.3.0, 2.10.3-GCCcore-12.2.0, 2.11.4-GCCcore-12.3.0, 2.11.5-GCCcore-13.2.0, 2.12.7-GCCcore-13.3.0 (D)
- **libxml2-python**: 2.11.4-GCCcore-12.3.0
- **libxslt**: 1.1.34-GCCcore-11.2.0
- **libyaml**: 0.2.5-GCCcore-11.2.0, 0.2.5-GCCcore-13.2.0 (D)
- **libzip**: 1.10.1-GCCcore-13.2.0
- **M4**: 1.4.18-GCCcore-9.3.0, 1.4.18-GCCcore-10.2.0, 1.4.18-GCCcore-10.3.0, 1.4.18, 1.4.19-GCCcore-11.2.0, 1.4.19-GCCcore-11.3.0, 1.4.19-GCCcore-12.2.0, 1.4.19-GCCcore-12.3.0, 1.4.19-GCCcore-13.2.0, 1.4.19-GCCcore-13.3.0, 1.4.19 (D)
- **minizip**: 1.1-GCCcore-11.2.0
- **ncurses**: 6.1, 6.2-GCCcore-9.3.0, 6.2-GCCcore-10.2.0, 6.2-GCCcore-10.3.0, 6.2-GCCcore-11.2.0, 6.2, 6.3-GCCcore-11.3.0, 6.3-GCCcore-12.2.0, 6.3, 6.4-GCCcore-12.3.0, 6.4-GCCcore-13.2.0, 6.4, 6.5-GCCcore-13.3.0, 6.5 (D)
- **nghttp2**: 1.48.0-GCC-11.2.0
- **nghttp3**: 0.6.0-GCCcore-11.2.0
- **ngtcp2**: 0.7.0-GCC-11.2.0
- **nodejs**: 14.17.6-GCCcore-11.2.0, 18.17.1-GCCcore-12.3.0
- **NSPR**: 4.30-GCCcore-10.3.0, 4.35-GCCcore-12.3.0 (D)
- **NSS**: 3.65-GCCcore-10.3.0, 3.89.1-GCCcore-12.3.0 (D)
- **OpenSSL**: 1.1, 3 (D)
- **PCRE**: 8.45-GCCcore-11.2.0, 8.45-GCCcore-12.3.0 (D)
- **PCRE2**: 10.36-GCCcore-10.3.0, 10.37-GCCcore-11.2.0, 10.42-GCCcore-12.3.0 (D)
- **pybind11**: 2.7.1-GCCcore-11.2.0, 2.11.1-GCCcore-12.3.0, 2.11.1-GCCcore-13.2.0 (D)
- **psutil**: 5.9.4-GCCcore-11.2.0
- **pugixml**: 1.12.1-GCCcore-11.2.0
- **ruamel.yaml**: 0.18.6-GCCcore-13.2.0
- **SQLite**: 3.35.4-GCCcore-10.3.0, 3.36-GCCcore-11.2.0, 3.38.3-GCCcore-11.3.0, 3.39.4-GCCcore-12.2.0, 3.42.0-GCCcore-12.3.0, 3.43.1-GCCcore-13.2.0, 3.45.3-GCCcore-13.3.0 (D)
- **util-linux**: 2.36-GCCcore-10.3.0, 2.37-GCCcore-11.2.0, 2.39-GCCcore-12.3.0, 2.40-GCCcore-13.3.0 (D)
- **wpebackend-fdo**: 1.13.1-GCCcore-11.2.0

- **foss**: 2021b, 2023b (D)
- **gfbf**: 2023a, 2023b (D)
- **gompi**: 2021a, 2021b, 2022a, 2023a, 2023b (D)
- **iimpi**: 2021a, 2023a, 2024a (L,D)
- **nettle**: 3.7.3-GCCcore-11.2.0
- **networkx**: 2.6.3-foss-2021b
- **Yasm**: 1.3.0-GCCcore-13.3.0

---

# Python Virtual Environments

See the main page: [Using Python on chip](https://umbc.atlassian.net/wiki/spaces/faq/pages/1033535508/Using+Python+on+chip)

# [Back to Main Page](https://umbc.atlassian.net/wiki/spaces/faq/pages/1082589207/UMBC+HPCF+-+chip)
