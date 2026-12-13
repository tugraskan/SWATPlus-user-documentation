---
description: ID of the receiving object
---

# obj\_id

**Code reference:** `ob(i)%obtypno_out(isp)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L372)).

The ID of the receiving object is a foreign key referencing the object ID ([id](id.md)) in the connect file of the receiving object.

SWAT+ [uses this number as the row position](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hyd_connect.f90#L221-L276) of the receiver in its connect file, so [IDs](id.md) must run 1, 2, 3, ... in row order.
