---
description: "Sediment outflow"
---

# sed_out

**Code reference:** `chsd_d(ichan)%sed_out` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L260)).

[`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L415) records daily outgoing bulk sediment `ob(icmd)%hd(1)%sed` after [`sd_channel_sediment3`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L153-L298) applies floodplain deposition, bank erosion, and in-channel deposition (bed erosion is excluded because `!ht1 = ht1 + bed_ero` is commented out; `chl <= 1.e-3` km bypass writes `ht1%sed`).

**Unit:** tons. In `channel_sdmorph_{mon,yr}`, daily values are summed across complete calendar months (omitting any partial final month), and `channel_sdmorph_aa` divides by `time%yrs_prt` via `//` ([per-channel writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L20-L68)). In `basin_sd_chamorph`, `_mon` divides the channel-summed monthly total by the calendar month length (`//`), `_yr` keeps the undivided yearly sum, and `_aa` applies `// time%day_end_yr` cumulatively at each year-end before `// time%days_prt` at simulation end ([basin writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L25-L70); [division operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L850-L912)).

[Back to the SD channel morphology schema](sd-channel-morphology.md).
