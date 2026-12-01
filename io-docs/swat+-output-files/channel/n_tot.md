---
description: "Total nitrogen"
---

# n_tot

**Code reference:** `chsd_d(ichan)%n_tot` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L277)).

[`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L429) sums the four outgoing nitrogen species in `ob(icmd)%hd(1)` (`0.` on the `chl <= 1.e-3` km bypass):

$$N_{\text{tot}} = M_{\text{orgn}} + M_{\text{no3}} + M_{\text{nh3}} + M_{\text{no2}}$$

where $N_{\text{tot}}$ is total outgoing nitrogen (`n_tot`, kg N), $M_{\text{orgn}}$ is organic nitrogen (`hd(1)%orgn`, kg N), $M_{\text{no3}}$ is nitrate nitrogen (`hd(1)%no3`, kg N), $M_{\text{nh3}}$ is ammonia nitrogen (`hd(1)%nh3`, kg N), and $M_{\text{no2}}$ is nitrite nitrogen (`hd(1)%no2`, kg N).

**Unit:** kg N (`kg` in units row). In `channel_sdmorph_{mon,yr}`, daily values are averaged over the calendar month length or `time%day_end_yr` (omitting any partial final month), and `channel_sdmorph_aa` divides the multi-year sum by `time%days_prt` ([per-channel writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L20-L68)). In `basin_sd_chamorph_{mon,yr}`, daily values are summed across channels and complete months without day-count division, and `basin_sd_chamorph_aa` divides by `time%yrs_prt` instead of `time%days_prt` ([basin writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L25-L70); [division operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L850-L912)).

[Back to the SD channel morphology schema](sd-channel-morphology.md).
