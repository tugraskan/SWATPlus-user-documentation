---
description: "Precipitation volume on the channel surface"
---

# precip

**Code reference:** `ch_wat_d(ichan)%precip` ([water-body declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/water_body_module.f90#L9); [individual writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115); [basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L49-L95)).

[`sd_channel_sediment3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L73-L106) zeroes daily `precip` first and, when daily inlet volume exceeds `1.e-6` m3, computes direct precipitation volume on the channel surface:

$$V_{\text{precip}} = 10 \times P \times A$$

where $V_{\text{precip}}$ is channel precipitation volume (`precip`, m3), $P$ is daily station precipitation depth (`wst%weat%precip`, mm), and $A$ is channel surface area (`area`, ha). This volume is added to routed inflow after `flo_in` is recorded, and stays `0.` when inlet volume is `<= 1.e-6` m3 or when a channel with `chl <= 1.e-3` km bypasses [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L377-L389).

**Unit:** m3 (volume, not ha-m). Monthly and yearly values sum daily volumes across complete calendar months (omitting any partial final month); average-annual values divide the multi-year total by `time%yrs_prt` in both `channel_sd_aa` and `basin_sd_cha_aa`.

[Back to the SD channel general schema](sd-channel-general.md).
