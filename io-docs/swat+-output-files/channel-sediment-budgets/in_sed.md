---
description: "Incoming sediment mass entering the SWAT-DEG channel."
---

# in_sed

**Code reference:** `ch_sed_bud(ich)%in_sed` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L64); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L375)).

Total sediment mass entering the SWAT-DEG channel (`ch_in_d(ich)%sed`), taken from `ht1` after water-allocation transfers, aquifer-link inflow, and `gwflow` exchanges and before channel sediment and nutrient routing ([inflow snapshot](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L156)). Near-zero-length bypassed channels (`chl <= 1.e-3` km) report `0`.

**Unit:** tons (`tons/yr` in `_aa`).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt`. Basin rows sum across all SWAT-DEG channels (`chsednut_add` and `chsednut_div` in [`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
