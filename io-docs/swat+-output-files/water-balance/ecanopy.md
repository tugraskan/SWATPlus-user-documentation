---
description: "Canopy evaporation"
---

# ecanopy

**Code reference:** `bwb_d%ecanopy` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L14)).

Evaporation of intercepted water from full-HRU plant canopies (`canev`), limited by potential ET and water in canopy storage `canstor(j)`. Because `sq_canopyint` runs only when Green–Ampt infiltration is enabled (`gampt = 1`), `ecanopy` remains zero under curve-number runoff (`gampt = 0`). HRU-LTE writes zero. Monthly and yearly rows sum daily values; `_aa` divides by `time%yrs_prt`. [Canopy call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L261-L264), [Canopy evaporation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/et_act.f90#L97-L108), [HRU assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L745), [HRU-LTE assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L377).

**Unit:** mm (mm/yr for `_aa`, printed as `mm`).

[Back to the output table](README.md).
