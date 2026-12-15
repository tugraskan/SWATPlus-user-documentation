---
description: "Incoming connection fraction"
---

# frac_in

**Code reference:** `ob(iob)%frac_in(iin)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L382)).

Incoming connection fraction.

Position 12 of the incoming data prefix carries this value. Each row in the dormant writer represents one incoming connection of the receiving object. The routing code uses this fraction when it scales the upstream constituent record for its incoming diagnostic on non-HRU/RU/HRU-LTE receivers. [Data write](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hcsin_output.f90#L22-L62) · [Incoming fraction applied](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L208-L216)

**Unit:** fraction.

The pinned source has no active call to this report writer. See the [family status and layouts](README.md).
