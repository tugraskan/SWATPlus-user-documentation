---
description: Object unit index in SWAT+ landscape losses output files.
---

# unit

**Code reference:** [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L81), [`hru_lte_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_output.f90#L37), [`lsu_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/lsu_output.f90#L88), [`basin_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_output.f90#L86)

Internal sequential object index of the reporting unit written to `unit`:

* **HRU (`hru_ls_*`):** HRU index `j` across all daily, monthly, yearly, and average-annual writers ([`hru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L81)).
* **HRU-LTE (`hru-lte_ls_*`):** HRU-LTE index `isd` ([`hru_lte_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_output.f90#L37)).
* **Landscape unit (`lsunit_ls_*`):** LSU output index `ilsu` ([`lsu_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/lsu_output.f90#L88)).
* **Basin (`basin_ls_*`):** Hardcoded string `"       1"` in all time-step files ([`basin_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_output.f90#L86)).
