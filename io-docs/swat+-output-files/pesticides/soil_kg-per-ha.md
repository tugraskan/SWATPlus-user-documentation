---
description: "Total pesticide mass stored across all soil layers at the end of the day in HRU and landscape output (kg/ha)."
---

# soil_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%soil` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L9); [soil summation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_soil_tot.f90#L29-L32)).

Total pesticide mass stored in the soil profile at the end of the day, computed in [`pest_soil_tot.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_soil_tot.f90#L29-L32) by summing across all soil layers:

$$
S_{\text{soil}} = \sum_{l=1}^{n_{\text{ly}}} M_{\text{soil},l}
$$

where $S_{\text{soil}}$ is the reported soil storage (`soil_kg/ha`, kg/ha), $n_{\text{ly}}$ is the number of soil layers (`soil(j)%nly`), and $M_{\text{soil},l}$ is the pesticide mass in layer $l$ (`cs_soil(j)%ly(l)%pest(k)`, kg/ha).

**Unit:** `kg/ha`.

Monthly and yearly rows divide accumulated daily storage by calendar month length or `time%day_end_yr`, and average-annual rows divide by `time%days_prt` ([averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L174-L179)). Only complete calendar months transfer into yearly/average-annual accumulators, and `basin_ls_pest_*` reports unweighted HRU sums without resetting `bpestb_y` at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
