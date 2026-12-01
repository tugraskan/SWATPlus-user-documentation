---
description: "HRU object name (or first HRU name in basin files) in HRU and landscape pesticide output."
---

# name

**Code reference:** `ob(iob)%name` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L335); [HRU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_pesticide_output.f90#L25-L39)).

Object name (up to 16 characters) of the HRU (`iob = sp_ob1%hru + j - 1`) in `hru_pest_*`. In `basin_ls_pest_*`, the writer sets `iob = sp_ob1%hru` ([basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_ls_pest_output.f90#L24-L45)), so every basin row prints the first HRU's name rather than a basin label.

**Unit:** none (object name).

Written in both TXT and CSV outputs across all four reporting periods.

[Back to schema](hru-landscape-pesticide-balance.md).
