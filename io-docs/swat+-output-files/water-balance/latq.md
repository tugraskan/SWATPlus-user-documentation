---
description: "Lateral soil flow including shallow groundwater discharge for HRU-LTEs"
---

# latq

**Code reference:** `bwb_d%latq` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L10)).

The full-HRU record uses `latq(j)` after the subsurface lag calculation. HRU-LTE reports `flowlat + hlt(isd)%gwflow`, so its value includes shallow groundwater discharge. Monthly and yearly rows sum daily values; `_aa` divides by `time%yrs_prt`. [subsurface lag](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/swr_substor.f90#L52-L73), [full HRU](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L737), [HRU-LTE](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L373).

**Unit:** mm (mm/yr for `_aa`, printed as `mm`).

[Back to the output table](README.md).
