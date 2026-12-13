---
description: "Large aggregates storage in the channel"
---

# lag_stor

**Code reference:** `ch_stor(ichan)%lag` ([field declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L49); [array declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L107); [basin storage](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L157)).

Current in-channel large aggregates mass retained after [`ch_rtmusk`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_rtmusk.f90#L175-L208) separates floodplain storage and applies transmission-loss scaling. Because [`sd_channel_sediment3`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_sediment3.f90#L153-L298) updates bulk `sed` without adjusting individual particle classes, particle-class storage totals can differ from `sed_stor`.

**Unit:** tons. Because accumulation into `ch_stor_m`, `ch_stor_y`, and `ch_stor_a` is commented out ([commented accumulators](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_output.f90#L18)), **all four intervals (`_day`, `_mon`, `_yr`, `_aa`) print the instantaneous `ch_stor` value on the reporting date** ([individual writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_output.f90#L33-L115); [basin writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_sdchannel_output.f90#L21,34,53,74,92)).

[Back to the SD channel general schema](sd-channel-general.md).
