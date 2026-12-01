---
description: "Groundwater baseflow entering the channel"
---

# geo_bf

**Code reference:** `chsd_d(ichan)%aqu_in` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L256)).

[`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L122) converts daily 1-D aquifer inflow (`aq_ch%flo`, linked to the channel object) into a mean daily baseflow rate (`0.` when `chl <= 1.e-3` km bypasses the controller):

$$Q_{\text{aqu}} = \frac{V_{\text{aqu}}}{86{,}400}$$

where $Q_{\text{aqu}}$ is linked 1-D aquifer inflow rate (`geo_bf`, m3/s) and $V_{\text{aqu}}$ is daily aquifer inflow volume (`aq_ch%flo`, m3).

**Unit:** m3/s. In `channel_sdmorph_{mon,yr}`, daily values are averaged over the calendar month length or `time%day_end_yr` (omitting any partial final month), and `channel_sdmorph_aa` divides the multi-year sum by `time%days_prt` ([per-channel writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L20-L68)). In `basin_sd_chamorph_{mon,yr}`, daily values are summed across channels and complete months without day-count division, and `basin_sd_chamorph_aa` divides by `time%yrs_prt` instead of `time%days_prt` ([basin writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L25-L70); [division operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L850-L912)).

[Back to the SD channel morphology schema](sd-channel-morphology.md).
