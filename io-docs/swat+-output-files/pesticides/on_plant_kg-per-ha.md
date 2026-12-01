---
description: "Pesticide stored on plant foliage at the end of the day in HRU and landscape output (kg/ha)."
---

# on_plant_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%plant` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L8); [storage update](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_soil_tot.f90#L24-L28)).

End-of-day pesticide mass stored on plant foliage. At the end of the HRU daily step, `pest_soil_tot` loops over plants `ipl = 1, pcom(j)%npl` and assigns `cs_pl(j)%pl_on(ipl)%pest(k)` into `plant`, overwriting earlier plants rather than summing; only the last plant's foliar pool is reported when multiple plants share an HRU. When `pcom(j)%npl == 0`, the field retains its prior day's value because the daily reset preserves storage components ([daily reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L162-L167); [multiplication operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L122-L147)).

**Unit:** `kg/ha`.

In `hru_pest_*`, monthly and yearly rows average accumulated daily storage over calendar month length or `time%day_end_yr`, and average-annual rows divide by `time%days_prt` ([averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L174-L178)). Monthly values transfer to yearly/average-annual accumulators only at calendar month end (`time%end_mo == 1`), omitting a trailing partial month from the numerator while still dividing by full-span day counts. In `basin_ls_pest_*`, daily values are unweighted sums across the selected HRUs, and the yearly accumulator `bpestb_y` is never reset after year-end ([basin sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_ls_pest_output.f90#L30-L34); [missing reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_ls_pest_output.f90#L72-L87)).

[Back to schema](hru-landscape-pesticide-balance.md).
