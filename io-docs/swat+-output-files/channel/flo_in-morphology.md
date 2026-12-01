---
description: "Channel inflow"
---

# flo_in

**Code reference:** `chsd_d(ichan)%flo_in` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L255)).

[`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L154) converts daily inlet water volume `ht1%flo` (routed inflows, transfers, and linked 1-D aquifer inflow, before channel rainfall or overbank flow) to mean daily discharge:

$$Q_{\text{in}} = \frac{V_{\text{in}}}{86{,}400}$$

where $Q_{\text{in}}$ is channel inflow rate (`flo_in`, m3/s) and $V_{\text{in}}$ is daily inlet volume (`ht1%flo`, m3). For channels with `chl <= 1.e-3` km, [`command`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L379-L404) copies loop temporary `ht1` (only the last incoming contribution).

**Unit:** m3/s. In `channel_sdmorph_{mon,yr}`, daily values are averaged over the calendar month length or `time%day_end_yr` (omitting any partial final month), and `channel_sdmorph_aa` divides the multi-year sum by `time%days_prt` ([per-channel writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L20-L68)). In `basin_sd_chamorph_{mon,yr}`, daily values are summed across channels and complete months without day-count division, and `basin_sd_chamorph_aa` divides by `time%yrs_prt` instead of `time%days_prt` ([basin writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L25-L70); [division operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L850-L912)).

[Back to the SD channel morphology schema](sd-channel-morphology.md).
