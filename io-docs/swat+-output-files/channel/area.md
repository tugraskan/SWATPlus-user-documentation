---
description: "Area of the channel"
---

# area

**Code reference:** `ch_wat_d(ichan)%area_ha` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/water_body_module.f90#L8); [individual writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115); [basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L49-L95)).

When daily channel inlet volume exceeds `1.e-6` m3, [`sd_channel_sediment3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L82-L102) computes the channel water-surface footprint from channel length and width:

$$A = \frac{L_{\text{ch}} \times W_{\text{ch}}}{10}$$

where $A$ is channel surface area (`area`, ha), $L_{\text{ch}}$ is channel length (`sd_ch%chl`, km), and $W_{\text{ch}}$ is channel width (`sd_ch%chw`, m). When inlet volume is at or below `1.e-6` m3 (or when a channel with `chl <= 1.e-3` km bypasses [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L377-L389)), `area` retains its prior or initial value.

**Unit:** ha. Monthly (`_mon`) and yearly (`_yr`) reports average daily `area` over the calendar month length or `time%day_end_yr` (omitting any partial final month). Because `sd_channel_output` applies both `/` (`watbod_div`) and `//` (`watbod_ave`) with `time%yrs_prt` at simulation end ([average-annual water balance](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L104-L105)), `channel_sd_aa` divides `area` by `time%yrs_prt` squared; `basin_sd_cha_aa` divides once by `time%yrs_prt`.

[Back to the SD channel general schema](sd-channel-general.md).
