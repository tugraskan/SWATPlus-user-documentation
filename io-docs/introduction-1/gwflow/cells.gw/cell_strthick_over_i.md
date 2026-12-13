---
description: "Streambed thickness for channels in this cell, m"
---

# cell_strthick_over(i)

**Code reference:** `cell_strthick_over(i)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L193), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L472-L475)).

Optional column 16. Streambed thickness, in m, for every channel connection in this cell. It replaces `streambed_thick` of the connection's `chan_zone` ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L700-L702)). It has no effect on cells without a line in [chancell.gw](../chancell.gw/README.md).
