---
description: "Solute transport from solute.gw (1 = on)"
---

# solute

**Code reference:** `gw_solute_flag` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L491), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L250)).

1 turns the process on; 0 (or a missing setting) leaves it off. When on and [solute.gw](../solute.gw/README.md) exists, nitrate and phosphorus are transported in groundwater, plus the salt ions and other constituents named in `constituents.cs` ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1620-L1673)). If `solute.gw` is missing, SWAT+ sets the setting to 0 ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2034-L2036)).
