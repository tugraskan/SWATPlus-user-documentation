---
description: "Current channel water temperature"
---

# water_temp

**Code reference:** `wtemp` ([module declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L6); [individual writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L35,60,90,110); [reporting loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L578-L581)).

Column 66 of `channel_sd_{day,mon,yr,aa}` appends the shared scalar `wtemp` after `ch_out%temp` (omitted in 65-column [`basin_sd_cha_*`](basin-sd-channel-general.md)). When a channel is routed and not bypassed (`chl > 1.e-3` km), [`ch_temp`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_temp.f90#L452) and [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L111) compute:

$$T_w = 5.0 + 0.75\,T_{\text{air}}$$

where $T_w$ is estimated water temperature (`wtemp`, deg C) and $T_{\text{air}}$ is the weather station's daily mean air temperature (`wst%weat%tave`, deg C). Because `wtemp` is a single module variable and reporting runs in a separate loop after channel processing, every row in `channel_sd_day` and in longer-period (`_mon`, `_yr`, `_aa`) files prints the reporting-day value left by the last non-bypassed channel.

**Unit:** deg C.

[Back to the SD channel general schema](sd-channel-general.md).
