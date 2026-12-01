---
description: "Channel inflow depth"
---

# flo_in_mm

**Code reference:** `chsd_d(ichan)%flo_in_mm` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L273)).

[`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L155) normalizes daily inlet water volume `ht1%flo` by the channel's upstream drainage area (`0.` on bypass):

$$D_{\text{in}} = \frac{V_{\text{in}}}{10\,A_{\text{drain}}}$$

where $D_{\text{in}}$ is inflow depth (`flo_in_mm`, mm), $V_{\text{in}}$ is daily inlet volume (`ht1%flo`, m3), and $A_{\text{drain}}$ is channel drainage area (`ob%area_ha`, ha).

**Unit:** mm. In `channel_sdmorph_{mon,yr}`, daily values are summed across complete calendar months (omitting any partial final month), and `channel_sdmorph_aa` divides by `time%yrs_prt` via `//` ([per-channel writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L20-L68)). In `basin_sd_chamorph`, `_mon` divides the channel-summed monthly total by the calendar month length (`//`), `_yr` keeps the undivided yearly sum, and `_aa` applies `// time%day_end_yr` cumulatively at each year-end before `// time%days_prt` at simulation end ([basin writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L25-L70); [division operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L850-L912)).

[Back to the SD channel morphology schema](sd-channel-morphology.md).
