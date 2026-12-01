---
description: Input files for setting up the carbon model using SWAT+
---

# Carbon

The following input files are the minimum requirements to set up the carbon model using SWAT+. The dynamic carbon model runs when [carbon](../basin-1/codes.bsn/carbon.md) in `codes.bsn` is `2`.

| Input Files | Description |
| --- | --- |
| Basin ([codes.bsn](../basin-1/codes.bsn/), [parameters.bsn](../basin-1/parameters.bsn/)) | Files include control codes for basin-level processes simulation and basin-level parameters, respectively |
| Carbon ([carbon.bsn](carbon.bsn/), carbon\_lyr.bsn) | Basin-wide carbon parameters and per-layer decomposition coefficients; both files are required when `codes.bsn` `carbon = 2` |
| Climate ([weather-sta.cli](../climate/weather-sta.cli/), [weather-wgn.cli](../climate/weather-wgn.cli/), [pcp.cli](../climate/pcp.cli-and-precipitation-data-files.md), [tmp.cli](../climate/tmp.cli-and-temperature-data-files.md), [slr.cli](../climate/slr.cli-and-solar-radiation-data-files.md), [hmd.cli](../climate/hmd.cli-and-humidity-data-files.md), [wnd.cli](../climate/wnd.cli-and-wind-speed-data-files.md), [atmo.cli](../climate/atmo.cli/)) | Files list the weather stations and weather data for model input |
| Databases ([plants.plt](../databases/plants.plt/), [urban.urb](../databases/urban.urb/), [tillage.til](../databases/tillage.til/), [fertilizer.frt](../databases/fertilizer.frt/), [pesticide.pes](../databases/pesticide.pes/), [septic.sep](../databases/septic.sep/)) | SWAT+ database for plants, landuse, tillage, fertilizer and manure, pesticides, and septic systems, respectively |
| HRU ([hru-data.hru](../hydrologic-response-units/hru-data.hru/), [topography.hyd](../hydrology/topography.hyd/README.md), [hydrology.hyd](../hydrology/hydrology.hyd/README.md), [field.fld](../hydrology/field.fld/README.md), [snow.sno](../hydrology/snow.sno/README.md)) | Files contain the site-specific topographical and hydrological properties of HRUs |
| Landuse and Management ([landuse.lum](../landuse-and-management/landuse.lum/), [plant.ini](../landuse-and-management/plant.ini/), [management.sch](../landuse-and-management/management.sch/), [cntable.lum](../landuse-and-management/cntable.lum/), [cons\_prac.lum](../landuse-and-management/cons_practice.lum/README.md), [ovn\_table.lum](../landuse-and-management/ovn_table.lum/README.md)) | Files contain landuse information, management operations, and schedules necessary for crop growth |
| [Master File (file.cio)](../master-file-file.cio.md) | Files list the names of all input files used in a simulation run |
| Soils ([soils.sol](../soils/soils.sol/), soil\_lyr\_depths.sol, [nutrients.sol](../soils/nutrients.sol/)) | Files contain physical soil properties, customized soil layer depth, contents of nutrients and constituents as initialized in [soil\_plant.ini](../initialization/soil_plant.ini/). |
| Structural Practices ([tiledrain.str](../structural-practices/tiledrain.str/), [filterstrip.str](../structural-practices/filterstrip.str/), [grassedww.str](../structural-practices/grassedww.str/), [bmpuser.str](../structural-practices/bmpuser.str/), [septic.str](../structural-practices/septic.str/)) | Files contain parameters related to structural practices |
| Simulation ([time.sim](../simulation-settings/time.sim/), [print.prt](../simulation-settings/print.prt/), [object.prt](../simulation-settings/object.prt/), [carbon\_layers.prt](../simulation-settings/carbon_layers.prt/)) | Files control simulation time, and output files printed during the simulation. Carbon outputs are turned on with these rows in *print.prt*: `hru_cb_gl`, `hru_cb_trf`, `hru_cb_lyr`, `hru_cb_cpool`, `hru_cb_npool`, `hru_cb_plt`, `hru_cb_flux`, `hru_cb_drv`, `hru_cb_dyn`, `hru_cb_snap`, `lsu_cb_gl`, `lsu_cb_trf` and `lsu_cb_plt`. The older `hru_cb` and `hru_cb_vars` rows still turn on the legacy diagnostic files. |
