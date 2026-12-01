---
description: "Load of seo4 in each listed channel"
---

# seo4 load (kg/day)

**Code reference:** `chcs_d(chan_id)%cs(1)%tot_out` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_str_output.f90#L47)).

**Printed header value:** `fourth set of columns:  seo4 load (kg/day)` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_cha_read.f90#L80)).

The fourth set of columns holds the `tot_out` mass load (`chcs_d(chan_id)%cs(1)%tot_out`, set from `hcs2%cs(1)` in `sd_channel_control3`) of the first constituent slot, which the source comment labels `seo4`, for each listed channel. The source comment gives the unit as kg/day. The values are written with an `e14.6` edit descriptor. Note that `cs_streamobs_output` is unreachable in this source revision because `cs_obs_file` remains `0`. [Value loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_str_output.f90#L43-L48), [load source](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L483-L485), [format](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_str_output.f90#L68)

**Type:** real. **Unit:** kg/day.

[Back to the output table](../channel-stream-observation.md).
