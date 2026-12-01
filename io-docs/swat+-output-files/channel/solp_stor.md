---
description: "Soluble phosphorus storage in the channel"
---

# solp_stor

**Code reference:** `ch_stor(ichan)%solp` ([field declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L37); [array declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L105); [basin storage](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L155)).

Current in-channel soluble phosphorus (kg P) mass retained after [`ch_rtmusk`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtmusk.f90#L175-L208) separates floodplain storage and applies transmission-loss scaling (evaporation does not scale stored masses). With GWFlow solute transport enabled (`gw_solute_flag == 1`), [`gwflow_channel_exch`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_channel_exch.f90#L158-L218) modifies `ch_stor%solp` directly; [`ch_watqual4`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_watqual4.f90#L345) resets `ch_stor` to zero when `ht1%flo > 1.e-6` m3 and reach depth `rchdep <= 0.`.

**Unit:** kg. Because accumulation into `ch_stor_m`, `ch_stor_y`, and `ch_stor_a` is commented out ([commented accumulators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L18)), **all four intervals (`_day`, `_mon`, `_yr`, `_aa`) print the instantaneous `ch_stor` value on the reporting date** ([individual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115); [basin writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L21,34,53,74,92)).

[Back to the SD channel general schema](sd-channel-general.md).
