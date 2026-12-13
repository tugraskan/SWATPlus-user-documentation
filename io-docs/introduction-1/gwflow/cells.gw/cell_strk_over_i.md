---
description: "Streambed conductivity for channels in this cell, m/day"
---

# cell_strK_over(i)

**Code reference:** `cell_strK_over(i)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L193), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L468-L471)).

Optional column 15. Streambed hydraulic conductivity, in m/day, for every channel connection in this cell. It replaces `streambed_K` of the connection's `chan_zone` ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L696-L699)). It has no effect on cells without a line in [chancell.gw](../chancell.gw/README.md).
