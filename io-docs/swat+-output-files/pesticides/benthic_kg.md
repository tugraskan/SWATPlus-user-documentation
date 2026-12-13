---
description: "Pesticide mass remaining in channel or reservoir benthic sediment at end of day (kg)."
---

# benthic_kg

**Code reference:** `chpst_d(j)%pest(ipest)%benthic` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_pesticide_module.f90#L24); [channel benthic storage](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_rtpest.f90#L239-L245); [reservoir benthic storage](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_pest.f90#L193-L201)).

End-of-day pesticide mass stored in the active benthic sediment layer (`ch_benthic(ich)%pest(ipest)` or `res_benthic(jres)%pest(ipest)`) after settling, resuspension, diffusion, benthic decay, daughter formation, and burial. When channel flow is `<= 1.e-6` m3, `ch_rtpest` folds any remaining water mass into benthic storage ([channel transfer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_rtpest.f90#L239-L244)). Note that channel initialization computes benthic mass on an `mg` scale using the pesticide's own `pestdb(ipest_db)%ben_act_dep` ([`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_hydsed_init.f90#L264-L266)), whereas reservoir initialization copies `pest_water_ini(init)%benthic` directly without bed-mass scaling ([`res_initial.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_initial.f90#L111)).

**Unit:** `kg` (initial channel benthic mass enters on an `mg` basis if initialized > 0).

Like `water_stor_kg`, `benthic_kg` is **not** averaged by day counts in longer periods: channel writers multiply accumulated sums by day counts via `chpest_ave` (`//`), and reservoir `respest_ave` leaves accumulated daily sums unscaled while dividing `_aa` by `time%yrs_prt` only ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
