---
description: "Small aggregates entering the channel"
---

# sag_in

**Code reference:** `ch_in_d(ichan)%sag` ([field declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L46); [individual array](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L151); [basin array](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L159)).

Daily small aggregates mass entering the channel from routed upstream inflows (`ob%hin`), qualifying transfers (`ob%trans`), and linked 1-D aquifer inflow, recorded in [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L62-L157) before in-channel routing or sediment/nutrient transformations. Upstream hydrograph particle-size splits are summed directly and need not equal `sed_in`. When `chl <= 1.e-3` km, [`command`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L377-L389) bypasses `sd_channel_control3` and writes only the last incoming object's scaled `ht1` mass.

**Unit:** tons. Monthly and yearly reports sum daily masses across complete calendar months (omitting any final partial month); average-annual reports divide the multi-year total by `time%yrs_prt` in both `channel_sd_aa` ([individual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115)) and `basin_sd_cha_aa` ([basin writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L44-L95)).

[Back to the SD channel general schema](sd-channel-general.md).
