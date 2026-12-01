---
description: "Peak rate"
---

# peakr

**Code reference:** `chsd_d(ichan)%peakr` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L258)).

[`sd_channel_sediment3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L85-L86) scales channel flow rate by the peak-rate factor `prf` when `ht1%flo > 1.e-6` m3, and [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L413,439) stores the resulting daily peak flow rate:

$$Q_{\text{peak}} = \text{prf} \times \frac{V_{\text{ch}}}{86{,}400}$$

where $Q_{\text{peak}}$ is daily peak discharge (`peakr`, m3/s), $\text{prf}$ is the peak-rate adjustment factor (`sd_ch%prf`), and $V_{\text{ch}}$ is daily channel water volume (`m3`).

**Unit:** m3/s. In `channel_sdmorph_{mon,yr}`, daily values are averaged over the calendar month length or `time%day_end_yr` (omitting any partial final month), and `channel_sdmorph_aa` divides the multi-year sum by `time%days_prt` ([per-channel writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L20-L68)). In `basin_sd_chamorph_{mon,yr}`, daily values are summed across channels and complete months without day-count division, and `basin_sd_chamorph_aa` divides by `time%yrs_prt` instead of `time%days_prt` ([basin writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L25-L70); [division operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L850-L912)).

[Back to the SD channel morphology schema](sd-channel-morphology.md).
