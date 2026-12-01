---
description: "Daily ending aquifer pesticide storage, averaged over reporting period days in longer summaries (kg)."
---

# stor_ave_kg

**Code reference:** `aqupst_d(j)%pest(ipest)%stor_ave` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L12); [daily assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L366-L378)).

Daily ending pesticide mass (`cs_aqu(iaq)%pest(ipest)`), identical to daily `stor_final_kg` and subject to the same pesticide-loop ordering effect when a parent runs after its daughter ([daily snapshot](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L375-L378)).

**Unit:** `kg`.

In longer periods, `aqupest_div` leaves `stor_ave` as an unscaled sum while `aqupest_ave` (`//`) divides it by calendar month length in `_mon`, `time%day_end_yr` in `_yr`, and `time%days_prt` in `_aa` after `/ time%yrs_prt` ([averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L117-L130)). Because monthly sums transfer to yearly/average-annual accumulators only when `time%end_mo == 1`, any trailing partial month is omitted from the numerator while still counted in `time%day_end_yr` and `time%days_prt` ([individual periods](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L44-L90); [basin periods](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aqu_pest_output.f90#L53-L99)).

[Back to schema](aquifer-pesticide-balance.md).
