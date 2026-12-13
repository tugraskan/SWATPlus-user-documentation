---
description: Pointer to the pathogen initialization file
---

# path

**Code reference:** `sol_plt_ini(ii)%pathc` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_module.f90#L133)).

Foreign key referencing [name](../path_hru.ini/name.md) in [**path\_hru.ini**](../path_hru.ini/). During setup, [`hru_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_read.f90#L102-L103) resolves `pathc` into `sol_plt_ini(isp_ini)%path`, which [`pathogen_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pathogen_init.f90#L72) uses to set the starting HRU soil and plant pathogen values. The daily HRU pathogen routines take their parameters from each pathogen's own [pathogens.pth](../../databases/pathogens.pth/README.md) record ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_process.f90#L33)); SWAT+ dev before `f1fcdc5` used this `path` record number there too.
