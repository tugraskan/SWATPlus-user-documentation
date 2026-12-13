---
description: "Mean daily channel outflow rate"
---

# flo_out

**Code reference:** `ch_out_d(ichan)%flo` ([field declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L34); [individual array](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L165); [basin array](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L169)).

[`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_control3.f90#L339-L381,433-434) records daily channel outflow from `ob(icmd)%hd(1)%flo` after routing and after [`wallo_withdraw`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_withdraw.f90#L73-L85), converting daily volume to mean discharge:

$$Q_{\text{out}} = \frac{V_{\text{out}}}{86{,}400}$$

where $Q_{\text{out}}$ is mean daily channel outflow rate (`flo_out`, m3/s) and $V_{\text{out}}$ is daily outgoing water volume (`ob(icmd)%hd(1)%flo`, m3). When `chl <= 1.e-3` km, [`command`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L379-L391) passes the full inflow downstream (`ob%hd(1)`) while copying loop temporary `ht1` (only the last incoming contribution) into `ch_out_d`.

**Unit:** m3/s. In `channel_sd_{mon,yr}`, daily rates are averaged over the calendar month length or `time%day_end_yr` (omitting any final partial month), and `channel_sd_aa` divides the multi-year sum of yearly means by `time%yrs_prt` ([individual writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_output.f90#L33-L115)). In `basin_sd_cha_{mon,yr}`, daily flows are summed across channels and complete months **without** day-count division, and `basin_sd_cha_aa` divides by `time%yrs_prt` ([basin writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_sdchannel_output.f90#L44-L95)).

[Back to the SD channel general schema](sd-channel-general.md).
