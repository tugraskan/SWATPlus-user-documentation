---
description: "Total suspended sediment concentration"
---

# tot_ssed

**Code reference:** `ch_d(jrch)%tot_ssed` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_module.f90#L181)).

Total suspended sediment concentration in the channel. In SWAT+ dev (`aa4179fe`), the `case ("chan")` routing branch in [`command`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L305-L310) is commented out, while [`channel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_output.f90#L1-L72) and [`basin_channel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_channel_output.f90#L1-L69) still execute after `time%yrs > pco%nyskip` ([individual caller](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L574-L576); [basin caller](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L638)), so this column prints `0.000` when `sp_ob%chan > 0`. Note that [`ch_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_module.f90#L356-L418) sums concentrations rather than flow-weighting, and [`ch_div`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_module.f90#L420-L482) divides `_aa` by `time%yrs_prt`.

**Unit:** mg/L (units row prints `----`, [units declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_module.f90#L317-L338)). Both [`channel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_output.f90#L37-L68) and [`basin_channel_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_channel_output.f90#L33-L64) sum daily `ch_d` values across complete calendar months (without dividing by day counts in `_mon` or `_yr`), omit any final partial month from `_yr` and `_aa`, and divide `_aa` by `time%yrs_prt`.

[Back to the alternate channel routing schema](alternate-channel-routing.md).
