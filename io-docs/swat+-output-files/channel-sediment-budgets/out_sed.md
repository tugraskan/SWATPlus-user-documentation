---
description: "Outgoing sediment mass leaving the SWAT-DEG channel."
---

# out_sed

**Code reference:** `ch_sed_bud(ich)%out_sed` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_module.f90#L65); [assignment](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_control3.f90#L385)).

Sediment mass leaving the SWAT-DEG channel in the release hydrograph (`ht2%sed`) after floodplain deposition, bank erosion, channel deposition, Muskingum/variable-storage routing, and point-of-diversion allocation. Calculated bed erosion (`bed_ero`) is not added to `ht1` or `ht2`. Near-zero-length bypassed channels (`chl <= 1.e-3` km) report `0`.

**Unit:** tons (`tons/yr` in `_aa`).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt`. Basin rows sum across all SWAT-DEG channels ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
