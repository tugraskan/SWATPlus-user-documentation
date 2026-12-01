---
description: "Average bankfull velocity"
---

# velav_bf

**Code reference:** `chsd_d(ichan)%velav_bf` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L280)).

[`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L432) copies `sd_ch_vel(ich)%vel_bf`. Because `sd_ch_vel%vel_bf` is never assigned anywhere in SWAT+ dev (`aa4179fe`), **`velav_bf` always prints `0.000`** in all reporting intervals.

**Unit:** m/s. In `channel_sdmorph_{mon,yr}`, daily values are averaged over the calendar month length or `time%day_end_yr` (omitting any partial final month), and `channel_sdmorph_aa` divides the multi-year sum by `time%days_prt` ([per-channel writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L20-L68)). In `basin_sd_chamorph_{mon,yr}`, daily values are summed across channels and complete months without day-count division, and `basin_sd_chamorph_aa` divides by `time%yrs_prt` instead of `time%days_prt` ([basin writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L25-L70); [division operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L850-L912)).

[Back to the SD channel morphology schema](sd-channel-morphology.md).
