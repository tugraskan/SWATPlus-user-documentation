---
description: "Pesticide mass remaining in the channel or reservoir water column at end of day (kg)."
---

# water_stor_kg

**Code reference:** `chpst_d(j)%pest(ipest)%water` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L23); [channel storage](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L246-L251); [reservoir storage](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L193-L201)).

End-of-day pesticide mass remaining in the water column after transformations, exchanges, and outflow export (`ch_water(ich)%pest(ipest)` or `res_water(jres)%pest(ipest)`). In channels, [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L247-L250) retains $(1 - r_{\text{out}})\,M_w$; note that channel initialization converts `pest_water_ini` to `mg` via `* 1000.` ([`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_hydsed_init.f90#L262-L263)), whereas reservoir initialization copies `pest_water_ini` directly without volume scaling ([`res_initial.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_initial.f90#L110)). A reservoir with remaining volume $\le 1\;\text{m}^3$ skips `res_pest` and can repeat a prior day's value ([reservoir gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L39-L49)).

**Unit:** `kg` (initial channel water mass enters on an `mg` basis if initialized > 0).

In longer periods, `water_stor_kg` is **not** divided into a daily average: channel writers multiply accumulated daily storage by day counts via `chpest_ave` (`//`), and reservoir `respest_ave` leaves accumulated daily sums unscaled while dividing `_aa` by `time%yrs_prt` only ([channel operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L122-L140); [reservoir operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pesticide_module.f90#L118-L136)).

[Back to schema](channel-reservoir-pesticide-balance.md).
