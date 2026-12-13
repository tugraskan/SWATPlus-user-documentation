---
description: "Zone for streambed properties"
---

# chan_zone

**Code reference:** `chan_zone` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_chan_read.f90#L23), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_chan_read.f90#L62)).

Zone number, that is the line position in [zones.gw](../zones.gw/README.md). The connection takes `streambed_K` and `streambed_thick` from this zone, unless [cells.gw](../cells.gw/README.md) has `strK` or `strthick` values for the cell ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L694-L702)).
