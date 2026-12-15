---
description: "POD conveyance object number"
---

# conv_num (POD)

**Code reference:** `pou(ipou)%pod(ipod)%conv_num` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_allocation_module.f90#L20), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_allocation_read.f90#L95-L98)).

Integer index of the conveyance object (pipe or pump; default: `0`). It is only read in [`wallo_transfer.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_transfer.f90#L23), which is commented out at [`wallo_return.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_return.f90#L21) and never called in SWAT+ dev (`5d5a7a53`).
