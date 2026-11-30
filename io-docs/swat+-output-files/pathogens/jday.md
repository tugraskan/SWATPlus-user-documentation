---
description: "Day of year"
---

# jday

**Code reference:** `time%day` ([`time_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L18); [`hru_pathogen_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_pathogen_output.f90#L35-L93)).

Julian day of the year (`1–366`). On daily rows (`hru_path_day`), this is the simulated day; on monthly (`hru_path_mon`), yearly (`hru_path_yr`), and average-annual (`hru_path_aa`) rows, it is the Julian day on which the reported period closes (`time%end_mo == 1`, `time%end_yr == 1`, or `time%end_sim == 1`).

**Unit:** n/a (calendar identifier).

[Back to the output table](README.md).
