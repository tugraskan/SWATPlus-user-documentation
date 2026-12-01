---
description: "HRU plant-community identifier"
---

# plant_cov

**Code reference:** `lum(ilu)%plant_cov` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L302), [HRU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L61-L66)).

HRU rows (`hru_wb_*`) append this identifier in column 50 after the 42 numeric water-balance fields. `wb_hdr_units` omits column 50. LSU, HRU-LTE, and daily, monthly, and yearly basin rows stop at column 49 (`wet_stor`). [Basin average-annual rows](basin-average-annual.md) write the simulation/calibration label `cal_sim` under this heading ([basin `_aa` write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_output.f90#L215-L218)).

**Unit:** n/a (omitted from `wb_hdr_units`).

[Back to the output table](README.md).
