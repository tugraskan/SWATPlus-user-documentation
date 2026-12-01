---
description: "Evaporation volume from the channel surface"
---

# evap

**Code reference:** `ch_wat_d(ichan)%evap` ([water-body declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/water_body_module.f90#L10); [individual writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115); [basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L49-L95)).

[`ch_rtmusk`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtmusk.f90#L210-L225) computes daily evaporation volume from potential evapotranspiration, the reach evaporation coefficient, and channel surface area, capped at available in-channel water storage:

$$E_{\text{ch}} = \min\!\left(V_{\text{stor}},\, \frac{\text{evrch} \times E_0 \times (1000\,L_{\text{ch}}\,W_{\text{ch}})}{1000}\right)$$

where $E_{\text{ch}}$ is channel evaporation volume (`evap`, m3), $V_{\text{stor}}$ is in-channel storage (`ch_stor%flo`, m3), $\text{evrch}$ is the reach evaporation coefficient, $E_0$ is daily potential evapotranspiration (`pet`, mm), $L_{\text{ch}}$ is channel length (`sd_ch%chl`, km), and $W_{\text{ch}}$ is channel width (`sd_ch%chw`, m). The loss is subtracted from `ch_stor%flo` only without scaling stored constituent masses.

**Unit:** m3 (volume, not ha-m). Monthly and yearly values sum daily volumes across complete calendar months (omitting any partial final month); average-annual values divide the multi-year total by `time%yrs_prt` in both `channel_sd_aa` and `basin_sd_cha_aa`.

[Back to the SD channel general schema](sd-channel-general.md).
