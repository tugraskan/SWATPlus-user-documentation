---
description: "Sediment leaving the channel"
---

# sed_out

**Code reference:** `ch_out_d(ichan)%sed` ([field declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L33); [individual array](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L163); [basin array](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L167)).

Daily bulk sediment leaving the channel after [`sd_channel_sediment3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L153-L298) applies floodplain deposition, bank erosion, and in-channel deposition (the bed-erosion term `!ht1 = ht1 + bed_ero` is commented out and excluded from `sed_out`). Allocation withdrawals in [`wallo_withdraw`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_withdraw.f90#L73-L85) reduce `ht2%flo` without scaling `sed_out`. Assigned to `ch_out_d` in [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L371-L372,433-434) (bypassed for `chl <= 1.e-3` km at [`command`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L377-L389)).

**Unit:** tons. Monthly and yearly reports sum daily masses across complete calendar months (omitting any final partial month); average-annual reports divide the multi-year total by `time%yrs_prt` in both `channel_sd_aa` ([individual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115)) and `basin_sd_cha_aa` ([basin writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L44-L95)).

[Back to the SD channel general schema](sd-channel-general.md).
