---
description: "Seepage volume out of the channel bottom"
---

# seep

**Code reference:** `ch_wat_d(ichan)%seep` ([water-body declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/water_body_module.f90#L11); [individual writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115); [basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L49-L95)).

[`ch_rtmusk`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtmusk.f90#L192-L208) computes daily transmission loss from channel-bed hydraulic conductivity, length, and width, capped at available in-channel storage:

$$V_{\text{seep}} = \min\!\left(V_{\text{stor}},\, 24\,K_{\text{bed}}\,L_{\text{ch}}\,W_{\text{ch}}\right)$$

where $V_{\text{seep}}$ is daily seepage volume (`seep`, m3), $V_{\text{stor}}$ is in-channel storage (`ch_stor%flo`, m3), $K_{\text{bed}}$ is channel-bed conductivity (`sd_ch%chk`, mm/h), $L_{\text{ch}}$ is channel length (`sd_ch%chl`, km), and $W_{\text{ch}}$ is channel width (`sd_ch%chw`, m). The router subtracts $V_{\text{seep}}$ and proportional constituent masses from `ch_stor`; when `bsn_cc%gwflow /= 0`, `ch_rtmusk` resets `seep = 0.` after subtraction so GWFlow runs print zero in this column.

**Unit:** m3 (volume, not ha-m). Monthly and yearly values sum daily volumes across complete calendar months (omitting any partial final month); average-annual values divide the multi-year total by `time%yrs_prt` in both `channel_sd_aa` and `basin_sd_cha_aa`.

[Back to the SD channel general schema](sd-channel-general.md).
