---
description: "Concentration of seo4 in each listed channel"
---

# seo4 conc (g/m3)

**Code reference:** `chcs_d(chan_id)%cs(1)%conc` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_str_output.f90#L35)).

**Printed header value:** `second set of columns:  seo4 conc (g/m3)` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_cha_read.f90#L78)).

The second set of columns holds the daily outflow concentration (`chcs_d(chan_id)%cs(1)%conc`, computed from outflow load divided by outflow volume in `sd_channel_control3`) of the first constituent slot, which the source comment labels `seo4`, for each listed channel. The source comment gives the unit as g/m3 (numerically equal to mg/L). The values are written with an `e14.6` edit descriptor. Note that `cs_streamobs_output` is unreachable in this source revision because `cs_obs_file` remains `0`. [Value loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_str_output.f90#L31-L36), [concentration source](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L483-L492), [format](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_str_output.f90#L68)

**Type:** real. **Unit:** g/m3.

[Back to the output table](../channel-stream-observation.md).
