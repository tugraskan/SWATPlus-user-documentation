---
description: "Fraction of water lost during use"
---

# loss_fr

**Code reference:** `wuse(iwuse)%loss_fr` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_allocation_module.f90#L158), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_use_read.f90#L49)).

Fraction of water lost during use (`fraction`; uninitialized in the derived-type definition). In `5d5a7a53`, [`wallo_use.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_use.f90#L56) instead multiplies stored inflow by `wuse_om_efflu%flo` (from [om_use.wal](../om_use.wal/README.md)) to compute effluent volume.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
