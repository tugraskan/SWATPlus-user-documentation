---
description: "Pesticide stored inside plant tissue at the end of the day in HRU and landscape output (kg/ha)."
---

# in_plant_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%in_plant` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pesticide_module.f90#L23); [storage update](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pest_soil_tot.f90#L25-L30)).

End-of-day pesticide mass stored inside plant tissue (`cs_pl(j)%pl_in(ipl)%pest(k)`) from root uptake. Like `on_plant_kg/ha`, [`pest_soil_tot.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pest_soil_tot.f90#L25-L30) sets `in_plant` to zero and sums the pool over all plants in the community, so it is `0` when the HRU has no plants. SWAT+ dev before `9ab884d` kept only the last plant's pool. For pesticides configured with the `harvest_sink` switch enabled, root uptake removes mass from soil without incrementing `pl_in`, keeping this storage at zero ([uptake and sink branch](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pest_pl_up.f90#L101-L115)).

**Unit:** `kg/ha`.

Monthly and yearly rows divide accumulated daily storage by calendar month length or `time%day_end_yr`, and average-annual rows divide by `time%days_prt` ([averaging operator](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pesticide_module.f90#L193)), omitting any final partial month from yearly/average-annual numerators. In `basin_ls_pest_*`, values are unweighted HRU sums ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
