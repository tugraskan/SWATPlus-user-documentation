---
description: "Loss fraction applied to each linked aquifer"
---

# aqu_loss_fr(iaq)

**Code reference:** `pipe(ipipe)%aqu_loss_fr(iaq)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_allocation_module.f90#L185), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_pipe_read.f90#L53)).

Array of `num_aqu` seepage loss fractions (`fraction`) appended to the pipe row.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
