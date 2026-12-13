---
description: "Bed erosion nitrate nitrogen contribution, set to zero in source."
---

# bed_no3

**Code reference:** `ch_sed_bud(ich)%bed_no3` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_module.f90#L76); [calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_sediment3.f90#L293); [assignment](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_control3.f90#L400)).

Nitrate nitrogen contributed by bed erosion (`bed_ero%no3`). In SWAT+ dev (`9ad57fee`), `sd_channel_sediment3` sets `bed_ero%no3 = 0.`, so this column always prints `0`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_module.f90#L434)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt`.

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
