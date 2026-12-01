---
description: "Channel outflow depth"
---

# flo_out_mm

**Code reference:** `chsd_d(ichan)%flo_out_mm` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L275)).

[`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L412,438) normalizes daily routed outflow volume `ob(icmd)%hd(1)%flo` by the channel's upstream drainage area (`0.` on bypass):

$$D_{\text{out}} = \frac{V_{\text{out}}}{10\,A_{\text{drain}}}$$

where $D_{\text{out}}$ is outflow depth (`flo_out_mm`, mm), $V_{\text{out}}$ is daily outgoing volume (`ob(icmd)%hd(1)%flo`, m3), and $A_{\text{drain}}$ is channel drainage area (`ob%area_ha`, ha).

**Unit:** mm. In `channel_sdmorph_{mon,yr}`, daily values are summed across complete calendar months (omitting any partial final month), and `channel_sdmorph_aa` divides by `time%yrs_prt` via `//` ([per-channel writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L20-L68)). In `basin_sd_chamorph`, `_mon` divides the channel-summed monthly total by the calendar month length (`//`), `_yr` keeps the undivided yearly sum, and `_aa` applies `// time%day_end_yr` cumulatively at each year-end before `// time%days_prt` at simulation end ([basin writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L25-L70); [division operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L850-L912)).

[Back to the SD channel morphology schema](sd-channel-morphology.md).
