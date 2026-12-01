---
description: "Channel bankfull width"
---

# width

**Code reference:** `chsd_d(ichan)%width` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L267)).

[`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L424) copies current channel width `sd_ch(ich)%chw` after morphological updates in `sd_channel_sediment3` (also populated from `sd_ch%chw` on the `chl <= 1.e-3` km bypass at [`command`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L379-L404)).

**Unit:** m. Retains the last complete-month value rather than averaging or summing across days ([addition operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L818-L848); [per-channel writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L20-L68)). If the final simulation year contains no complete calendar month, `chsd_y` stays `0.` and carries `0.` into `_aa`; basin files overwrite with the last channel in the `1..sp_ob%chandeg` loop ([basin writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L25-L70)).

[Back to the SD channel morphology schema](sd-channel-morphology.md).
