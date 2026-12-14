---
page_id: "1690402830"
title: "Weather Research and Forecasting Model (WRF)"
breadcrumb: "UMBC HPCF - chip > Available Software and Packages on chip (Not University-wide) > Weather Research and Forecasting Model (WRF)"
updated_at: "2026-06-03T18:16:29.816Z"
version: 2
url: "https://umbc.atlassian.net/wiki/spaces/faq/pages/1690402830/Weather+Research+and+Forecasting+Model+WRF"
---

# Weather Research and Forecasting Model (WRF)

- [What is WRF?](#WeatherResearchandForecastingModel(WRF)-WhatisWRF?)
  - [Key Components:](#WeatherResearchandForecastingModel(WRF)-KeyComponents:)
  - [Useful Links](#WeatherResearchandForecastingModel(WRF)-UsefulLinks)
  - [Available Modules](#WeatherResearchandForecastingModel(WRF)-AvailableModules)
    - [WRF:](#WeatherResearchandForecastingModel(WRF)-WRF:)
    - [WPS:](#WeatherResearchandForecastingModel(WRF)-WPS:)
- [Tutorial: Running a WRF Simulation](#WeatherResearchandForecastingModel(WRF)-Tutorial:RunningaWRFSimulation)
  - [Overview of Steps](#WeatherResearchandForecastingModel(WRF)-OverviewofSteps)
  - [Step 1: Setup Working Directory](#WeatherResearchandForecastingModel(WRF)-Step1:SetupWorkingDirectory)
  - [Step 2: Download Static Geographical Data (WPS\_GEOG)](#WeatherResearchandForecastingModel(WRF)-Step2:DownloadStaticGeographicalData(WPS_GEOG))
  - [Step 3: Download Meteorological Input Data (ERA5)](#WeatherResearchandForecastingModel(WRF)-Step3:DownloadMeteorologicalInputData(ERA5))
  - [Step 4: Configure & Run WRF Preprocessing System (WPS)](#WeatherResearchandForecastingModel(WRF)-Step4:Configure&RunWRFPreprocessingSystem(WPS))
    - [Step 4a: Configure namelist.wps](#WeatherResearchandForecastingModel(WRF)-Step4a:Configurenamelist.wps)
    - [Step 4b: Run geogrid.exe](#WeatherResearchandForecastingModel(WRF)-Step4b:Rungeogrid.exe)
    - [Step 4c: Link GRIB files and run ungrib.exe](#WeatherResearchandForecastingModel(WRF)-Step4c:LinkGRIBfilesandrunungrib.exe)
    - [Step 4d: Run metgrid.exe](#WeatherResearchandForecastingModel(WRF)-Step4d:Runmetgrid.exe)
  - [Step 5: Configure and Run WRF](#WeatherResearchandForecastingModel(WRF)-Step5:ConfigureandRunWRF)
    - [Step 5a: Setup the WRF run directory](#WeatherResearchandForecastingModel(WRF)-Step5a:SetuptheWRFrundirectory)
    - [Step 5b: Edit namelist.input](#WeatherResearchandForecastingModel(WRF)-Step5b:Editnamelist.input)
    - [Step 5c: Configure wrf.sbatch and run WRF](#WeatherResearchandForecastingModel(WRF)-Step5c:Configurewrf.sbatchandrunWRF)
    - [Step 5d: Verifying WRF output](#WeatherResearchandForecastingModel(WRF)-Step5d:VerifyingWRFoutput)

---

# What is WRF?

WRF is a state of the art mesoscale numerical weather prediction system designed for both atmospheric research and operational forecasting applications.

For researchers, WRF can produce simulations based on actual atmospheric conditions (i.e., from observations and analyses) or idealized conditions. WRF offers operational forecasting a flexible and computationally-efficient platform, while reflecting recent advances in physics, numerics, and data assimilation contributed by developers from the expansive research community.

## Key Components:

- **WPS (WRF Preprocessing System):** Prepares terrestrial and meteorological data data for use with WRF. Includes `geogrid.exe`, `ungrib.exe`, and `metgrid.exe`.
- **WRF:** The main model for running simulations. Includes `real.exe` (initial/boundary conditions) and `wrf.exe` (forecast model).
- **Post-processing tools:** ARWpost, NCL, UPP, and python based tools (eg, wrf-python) for analysis and visualization.

## Useful Links

- [WRF User’s Guide](https://umbc.atlassian.net/wiki/spaces/faq/pages/edit-v2/1690402830#Useful-Links)
- [WPS Namelist Best Practices](https://www2.mmm.ucar.edu/wrf/users/namelist_best_prac_wps.html)
- [WPS Geographical Data Downloads](https://www2.mmm.ucar.edu/wrf/users/download/get_sources_wps_geog.html)

## Available Modules

#### WRF:

```java
 Versions:
    WRF/4.4-foss-2022a-dmpar
    WRF/4.5.1-foss-2023a-dmpar
    WRF/4.6.1-foss-2024a-dmpar
```

#### WPS:

```java
 Versions:
    WPS/4.4-foss-2022a-dmpar
    WPS/4.6.0-foss-2024a-dmpar
```

# Tutorial: Running a WRF Simulation

This tutorial walks through running a complete WRF simulation on the chip cluster, from preprocessing through model execution. This example case simulates a snow storm event over the Mid Atlantic region from January 24th-26th, 2026 using ERA5 reanalysis data as initial and boundary conditions, with three nested domains at 9km, 3km and 1km resolution.

## Overview of Steps

1. Set up working directory
2. Download required data (ERA5 and WPS\_GEOG)
3. Run WPS (`geogrid.exe` → `ungrib.exe` → `metgrid.exe`)
4. Run WRF (`real.exe` → `wrf.exe`)

## Step 1: Setup Working Directory

First, start an interactive job using srun. This is useful for iterating/actively working on code. For example:

```java
srun --cluster=chip-cpu --partition=general --mem=10G --account=$group --time=5:00:00 --pty $SHELL
```

Now that you are on a compute node, load the required modules. We will be using WRF/WPS 4.4 for this tutorial.

```java
module load WRF/4.4-foss-2022a-dmpar
module load WPS/4.4-foss-2022a-dmpar
```

Now that you have loaded the modules, copy over both of the modules to your research storage. Choose a location within your research storage to use as a working directory for running WRF. When using WRF/WPS, it is not uncommon to have to make changes to files, recompile binaries to support different models, etc. To work around this, I copied over each of the install directories for the modules.

```java
cp -r $EBROOTWRF/WRF-4.4 ./
cp -r $EBROOTWPS/WPS-4.4 ./
```

## Step 2: Download Static Geographical Data (WPS\_GEOG)

WPS requires static geographical data (land use, terrain, soil type, etc.). Download the files via the link below. You can select either high or low resolution data files depending on your needs. For this example, I am downloading the high resolution versions.

[WPS\_GEOG Data Download Page](https://www2.mmm.ucar.edu/wrf/users/download/get_sources_wps_geog.html)

In the base of your WRF working directory, run the following.

```java
# Downloading the .tar.gz for the high resolution data files
# To download low resolution, use this link: https://www2.mmm.ucar.edu/wrf/src/wps_files/geog_low_res_mandatory.tar.gz
wget https://www2.mmm.ucar.edu/wrf/src/wps_files/geog_high_res_mandatory.tar.gz

# This will extract the .tar.gz file into a folder named WPS_GEOG
tar -xvf geog_high_res_mandatory.tar.gz
```

## Step 3: Download Meteorological Input Data (ERA5)

WRF requires gridded meteorological data to provide initial and lateral boundary conditions. ERA5 reanalysis from ECMWF/Copernicus is a common choice. In this tutorial, we will be using ERA5 data.

You will need both pressure level and surface level data covering your simulation domain and time period. Data can be downloaded from their website, or via the Climate Data Store API. A sample script for downloading via the CDS API will be included below.

Follow the instructions located on Climate Data Store’s website for setting up CDS API: <https://cds.climate.copernicus.eu/how-to-api>

Below is the sample Python script I used to download the ERA5 data for this simulation:

```java
import cdsapi
# Note: I had to use pip to install the cdsapi package prior to running the script

c = cdsapi.Client()

# Downloading pressure level data
c.retrieve(
    'reanalysis-era5-pressure-levels',
    {
        'product_type': 'reanalysis',
        'format': 'grib', # GRIB format for WRF
        'variable': [
            'geopotential', 'relative_humidity', 'temperature',
            'u_component_of_wind', 'v_component_of_wind',
            'specific_humidity'
        ],
        'pressure_level': [
            '1','2','3','5','7','10','20','30','50','70','100','125','150',
            '175','200','225','250','300','350','400','450','500','550',
            '600','650','700','750','775','800','825','850','875','900',
            '925','950','975','1000'
        ],
        'year': '2026',
        'month': '01',
        'day': ['24', '25', '26'],
        'time': [f"{h:02d}:00" for h in range(24)],
    },
    'era5_pressure.grib')

# Downloading surface/single level data
c.retrieve(
    'reanalysis-era5-single-levels',
    {
        'product_type': 'reanalysis',
        'format': 'grib',
        'variable': [
            '10m_u_component_of_wind', '10m_v_component_of_wind',
            '2m_dewpoint_temperature', '2m_temperature',
            'land_sea_mask', 'mean_sea_level_pressure',
            'sea_ice_cover', 'sea_surface_temperature',
            'skin_temperature', 'snow_depth', 'surface_pressure',
            'soil_temperature_level_1', 'soil_temperature_level_2',
            'soil_temperature_level_3', 'soil_temperature_level_4',
            'volumetric_soil_water_layer_1', 'volumetric_soil_water_layer_2',
            'volumetric_soil_water_layer_3', 'volumetric_soil_water_layer_4'
        ],
        'year': '2026',
        'month': '01',
        'day': ['24', '25', '26'],
        'time': [f"{h:02d}:00" for h in range(24)],
    },
    'era5_surface.grib')
```

## Step 4: Configure & Run WRF Preprocessing System (WPS)

Navigate to your WPS directory:

```java
cd WPS-4.4
```

### Step 4a: Configure `namelist.wps`

Configure your `namelist.wps` input file for your domain and simulation period. Below is an example for a 3-domain nested configuration centered over the Mid-Atlantic region:

Ensure you adjust the file path’s to reflect your directory structure. For this example, I will use $WORKINGDIR to refer to the path to the directory where I am running WRF/WPS from.

```java
&share
 wrf_core = 'ARW',
 max_dom = 3,
 start_date = '2026-01-24_00:00:00', '2026-01-24_00:00:00', '2026-01-24_00:00:00',
 end_date   = '2026-01-26_23:00:00', '2026-01-26_23:00:00', '2026-01-26_23:00:00',
 interval_seconds = 3600,
 io_form_geogrid = 2
/

&geogrid
 parent_id         =   1,   1,   2,
 parent_grid_ratio =   1,   3,   3,
 i_parent_start    =   1,  40,  60,
 j_parent_start    =   1,  25,  60,
 e_we              =  150, 220, 301,
 e_sn              =  130, 214, 301,
 geog_data_res = 'default','default','default',
 dx = 9000,
 dy = 9000,
 map_proj = 'lambert',
 ref_lat   =  39.00,
 ref_lon   = -79.50,
 truelat1  =  33.0,
 truelat2  =  45.0,
 stand_lon = -79.50,
 geog_data_path = '$WORKINGDIR/WPS_GEOG/'
 OPT_GEOGRID_TBL_PATH = '$WORKINGDIR/WPS-4.4/geogrid/'
/

&ungrib
 out_format = 'WPS',
 prefix = 'GRIBFILE',
/

&metgrid
 fg_name = 'GRIBFILE'
 io_form_metgrid = 2,
 OPT_METGRID_TBL_PATH = '$WORKINGDIR/WPS-4.4/metgrid/'
/
```

### Step 4b: Run `geogrid.exe`

`geogrid.exe` processes the static geographical data for the domains defined in `namelist.wps`

```java
mpirun -np 1 geogrid.exe
```

After it has finished, verify its success. Look at the output of the file `geogrid.log`, you should see…

```java
*** Successful completion of program geogrid.exe ***
```

### Step 4c: Link GRIB files and run `ungrib.exe`

Link your ERA5 GRIB data using the `link_grib.csh` script:

```java
./link_grib.csh $WORKINGDIR/era5_pressure.grib $WORKINGDIR/era5_surface.grib
```

Now, link the required variable table for your data. Since we are using ERA5 data from ECMWF, we will use the `Vtable.ECMWF` variable table:

```java
ln -sf ungrib/Variable_Tables/Vtable.ECMWF Vtable
```

Lastly, run `ungrib.exe`

```java
mpirun -np 1 ungrib.exe
```

Verify `ungrib.exe` ran successfully by checking `ungrib.log` for…

```java
*** Successful completion of program ungrib.exe ***
```

### Step 4d: Run `metgrid.exe`

`metgrid.exe` horizontally interpolates the meteorological data onto the WRF domains:

```java
mpirun -np 1 metgrid.exe
```

Verify `metgrid.exe` ran successfully by checking `metgrid.log` for

```java
*** Successful completion of program metgrid.exe ***
```

## Step 5: Configure and Run WRF

### Step 5a: Setup the WRF run directory

Navigate to the WRF run directory and link the required static files:

```java
cd $WORKINGDIR/WRF-4.4/run

ln -sf $EBROOTWRF/WRF-4.4/run/RRTM* .
ln -sf $EBROOTWRF/WRF-4.4/run/*.TBL .
ln -sf $EBROOTWRF/WRF-4.4/run/*.formatted .
ln -sf $EBROOTWRF/WRF-4.4/run/ozone* .
ln -sf $EBROOTWRF/WRF-4.4/run/CAM* .
```

Now, link the metgrid output to the WRF run directory:

```java
ln -sf $WORKINGDIR/WPS-4.4/met_em.d0* ./
```

### Step 5b: Edit `namelist.input`

`namelist.input` is the configuration file used to control WRF models. It defines simulation parameters for time, domain, resolution, and physical options. The domain parameters for `namelist.input` and `namelist.wps` **must be identical.**  Below is an example for the 3-domain snow storm case we are using:

```java
&time_control
 run_days                            = 0,
 run_hours                           = 71,
 run_minutes                         = 0,
 run_seconds                         = 0,
 start_year                          = 2026, 2026, 2026,
 start_month                         = 01,   01,   01,
 start_day                           = 24,   24,   24,
 start_hour                          = 00,   00,   00,
 end_year                            = 2026, 2026, 2026,
 end_month                           = 01,   01,   01,
 end_day                             = 26,   26,   26,
 end_hour                            = 23,   23,   23,
 interval_seconds                    = 3600,
 input_from_file                     = .true.,.true.,.true.,
 history_interval                    = 60,  30,  30,
 frames_per_outfile                  = 1, 1, 1,
 restart                             = .false.,
 restart_interval                    = 360,
 io_form_history                     = 2,
 io_form_restart                     = 2,
 io_form_input                       = 2,
 io_form_boundary                    = 2,
 auxhist2_outname                    = "wrfxtrm_d<domain>_<date>",
 auxhist2_interval                   = 60, 60, 60,
 io_form_auxhist2                    = 2,
 frames_per_auxhist2                 = 1, 1, 1,
 auxinput17_inname                   = 'wrfqnainp_d<domain>',
 auxinput17_interval                 = 360, 360, 360,
 io_form_auxinput17                  = 2,
/

&domains
 time_step                           = 36,
 time_step_fract_num                 = 0,
 time_step_fract_den                 = 1,
 max_dom                             = 3,
 e_we                                = 150,    220,    301,
 e_sn                                = 130,    214,    301,
 e_vert                              = 61,     61,     61,
 dzstretch_s                         = 1.1,
 p_top_requested                     = 1000,
 num_metgrid_levels                  = 38,
 num_metgrid_soil_levels             = 4,
 dx                                  = 9000,   3000,   1000,
 dy                                  = 9000,   3000,   1000,
 grid_id                             = 1,     2,     3,
 parent_id                           = 0,     1,     2,
 i_parent_start                      = 1,     40,    60,
 j_parent_start                      = 1,     25,    60,
 parent_grid_ratio                   = 1,     3,     3,
 parent_time_step_ratio              = 1,     3,     3,
 feedback                            = 1,
 smooth_option                       = 0,
 use_adaptive_time_step              = .true.,
 step_to_output_time                 = .true.,
 target_cfl                          = 1.2, 1.2, 1.2,
 max_step_increase_pct               = 5, 51, 51,
 starting_time_step                  = 36, 12, 4,
 max_time_step                       = 54, 18, 6,
 min_time_step                       = 18, 6, 2,
/

&physics
 mp_physics                          = 8,     8,     8,
 mp_zero_out                         = 2,
 mp_zero_out_thresh                  = 1.e-8,
 cu_physics                          = 3,     0,     0,
 ra_lw_physics                       = 4,     4,     4,
 ra_sw_physics                       = 4,     4,     4,
 bl_pbl_physics                      = 2,     2,     2,
 sf_sfclay_physics                   = 2,     2,     2,
 sf_surface_physics                  = 2,     2,     2,
 radt                                = 9,     3,     1,
 bldt                                = 0,     0,     0,
 cudt                                = 5,     0,     0,
 icloud                              = 1,
 num_land_cat                        = 21,
 sf_urban_physics                    = 0,     0,     0,
 fractional_seaice                   = 1,
 do_radar_ref                        = 1,
 hail_opt                            = 1,
/

&fdda
/

&dynamics
 hybrid_opt                          = 2,
 w_damping                           = 1,
 diff_opt                            = 2,      2,      2,
 km_opt                              = 4,      4,      4,
 diff_6th_opt                        = 2,      2,      2,
 diff_6th_factor                     = 0.12,   0.12,   0.12,
 base_temp                           = 290.
 damp_opt                            = 3,
 zdamp                               = 5000.,  5000.,  5000.,
 dampcoef                            = 0.2,    0.2,    0.2,
 khdif                               = 0,      0,      0,
 kvdif                               = 0,      0,      0,
 non_hydrostatic                     = .true., .true., .true.,
 moist_adv_opt                       = 2,      2,      2,
 scalar_adv_opt                      = 2,      2,      2,
 gwd_opt                             = 1,      0,      0,
 epssm                               = 0.1,    0.1,    0.1,
/

&bdy_control
 spec_bdy_width                      = 5,
 specified                           = .true.,
 spec_zone                           = 1,
 relax_zone                          = 4,
/

&grib2
/

&namelist_quilt
 nio_tasks_per_group = 0,
 nio_groups = 1,
/
```

### Step 5c: Configure `wrf.sbatch` and run WRF

After configuring `namelist.input`, you can run the WRF simulation! Due to how long these simulations can take, it is recommended to submit them via an SBATCH file so it can run without you needing to say logged in. Below is a sample SBATCH script to use to run WRF (e.g., wrf.sbatch):

```java
#!/bin/bash
#SBATCH --job-name=wrf_tutorial
#SBATCH --cluster=chip-cpu
#SBATCH --partition=general
#SBATCH --qos=medium
#SBATCH --time=1-00:00:00
#SBATCH --mem=64G
#SBATCH --output=wrf_%j.out
#SBATCH --error=wrf_%j.err
#SBATCH --ntasks=15
#SBATCH --account=pi_doit

module load WRF/4.4-foss-2022a-dmpar
module load OpenMPI/4.1.6-GCC-13.2.0

WORKINGDIR=/path/to/working/directory

cd $WORKINGDIR/WRF-4.4/run
mpirun -np $SLURM_NTASKS real.exe
mpirun -np $SLURM_NTASKS wrf.exe
```

Adjust the SBATCH script to utilize the correct Slurm account and working directory for your run. Additionally, you can allocate additional cores to the simulation by adjusting `#SBATCH --ntasks=15` to reflect how many cores you would like to use.

After making the necessary changes, run the SBATCH script:

```java
sbatch wrf.sbatch
```

### Step 5d: Verifying WRF output

Depending on how large your simulation is, how many cores are allocated, and the speed of those cores, the time to complete the simulation will vary. Once it completes, you can verify its success by looking at the last line of `rsl.out.0000` which should say…

```java
wrf: SUCCESS COMPLETE WRF
```

And inside your WRF-4.4/run directory, you should see a lot of files including…

- `wrfout_d<domain>_<date>` - the primary history output files from WRF. They contain the main model state and diagnostic variables at the interval specified by `history_interval` in `namelist.input`
- `wrfrst_d<domain>_<date>` - these are restart files, full model snapshots that allow you to resume a simulation from a specific point in time without rerunning from the beginning
- `wrfxtrm_d<domain>_<date>` - auxiliary extreme-value output files that track minimum and maximum values of key fields over the output interval
