---
description: "Pesticide stored on plant foliage at the end of the day in HRU and landscape output (kg/ha)."
---

# on_plant_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%plant` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pesticide_module.f90#L8); [storage update](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pest_soil_tot.f90#L25-L30)).

End-of-day pesticide mass stored on plant foliage. At the end of the HRU daily step, `pest_soil_tot` sets `plant` to zero and adds `cs_pl(j)%pl_on(ipl)%pest(k)` for each plant `ipl = 1, pcom(j)%npl`, so it reports the foliar pool of the whole plant community and is `0` when the HRU has no plants. SWAT+ dev before `9ab884d` kept only the last plant's pool, and kept the previous day's value with no plants. The daily reset itself preserves storage components ([daily reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L162-L167); [multiplication operator](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pesticide_module.f90#L122-L147)).

**Unit:** `kg/ha`.

In `hru_pest_*`, monthly and yearly rows average accumulated daily storage over calendar month length or `time%day_end_yr`, and average-annual rows divide by `time%days_prt` ([averaging operator](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pesticide_module.f90#L174-L178)). Monthly values transfer to yearly/average-annual accumulators only at calendar month end (`time%end_mo == 1`), omitting a trailing partial month from the numerator while still dividing by full-span day counts. In `basin_ls_pest_*`, daily values are unweighted sums across the selected HRUs ([basin sum](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_ls_pest_output.f90#L30-L34)); the yearly accumulator `bpestb_y` is reset after each yearly row ([year end](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_ls_pest_output.f90#L71-L89)).

[Back to schema](hru-landscape-pesticide-balance.md).
