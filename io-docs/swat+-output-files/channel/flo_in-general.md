---
description: "Mean daily channel inflow rate"
---

# flo_in

**Code reference:** `ch_in_d(ichan)%flo` ([field declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L32); [individual array](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L151); [basin array](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L159)).

[`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L62-L157) captures daily inlet volume from routed upstream inflows (`ob%hin`), qualifying water transfers (`ob%trans`), and linked 1-D aquifer inflow (`aq_ch`) before adding direct rainfall or handling overbank flow, and divides by `86400`:

$$Q_{\text{in}} = \frac{V_{\text{in}}}{86{,}400}$$

where $Q_{\text{in}}$ is mean daily channel inflow rate (`flo_in`, m3/s) and $V_{\text{in}}$ is daily inlet water volume (`ht1%flo`, m3). For channels with `chl <= 1.e-3` km, [`command`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L377-L389) bypasses `sd_channel_control3` and copies loop temporary `ht1` (only the last incoming object's scaled contribution).

**Unit:** m3/s. In `channel_sd_{mon,yr}`, daily rates are averaged over the calendar month length or `time%day_end_yr` (omitting any final partial month), and `channel_sd_aa` divides the multi-year sum of yearly means by `time%yrs_prt` ([individual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115)). In `basin_sd_cha_{mon,yr}`, daily flows are summed across channels and complete months **without** day-count division, and `basin_sd_cha_aa` divides by `time%yrs_prt` ([basin writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L44-L95)).

[Back to the SD channel general schema](sd-channel-general.md).
