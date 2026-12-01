---
description: "HRU management-schedule identifier"
---

# mgt_ops

**Code reference:** `lum(ilu)%mgt_ops` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L303), [HRU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L61-L66)).

HRU rows (`hru_wb_*`) append this identifier in column 51 after `plant_cov`. `wb_hdr_units` omits column 51. LSU, HRU-LTE, and daily, monthly, and yearly basin rows stop at column 49 (`wet_stor`). [Basin average-annual rows](basin-average-annual.md) write the calibration adjustment value `cal_adj` under this heading ([basin `_aa` write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_output.f90#L215-L218)).

**Unit:** n/a (omitted from `wb_hdr_units`).

[Back to the output table](README.md).
