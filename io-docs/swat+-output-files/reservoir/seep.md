---
description: "Seepage out of the reservoir bottom"
---

# seep

**Code reference:** `res_wat_d(j)%seep` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/water_body_module.f90#L11)).

Seepage out of the reservoir bottom.

**Unit:** m3.

Without GWFlow, the daily calculation uses `240 × k × area`. With GWFlow, the model calls the reservoir exchange routine (`seep_total`). The controller reduces a positive seepage loss if it exceeds available storage. Monthly and yearly values are totals over completed months, and average annual divides the yearly totals by `time%yrs_prt`. [Daily calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_control.f90#L171-L175), [Storage limit](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_control.f90#L195-L199), [GWFlow assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_reservoir.f90#L215), [Period handling](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/reservoir_output.f90#L31-L85)

[Back to the output table](README.md).
