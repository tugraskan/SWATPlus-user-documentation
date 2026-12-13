---
description: "Streambed thickness, m"
---

# streambed_thick

**Code reference:** `zones_strbed(i)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L97), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L401)).

Thickness of the streambed, in m. Each channel–cell connection takes the value of its `chan_zone`, unless the cell has a `strthick` value in [cells.gw](../cells.gw/cell_strthick_over_i.md) ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L694-L702)). The exchange rate is inversely proportional to it; see [bed_elev](../chancell.gw/bed_elev.md). A zero value makes the exchange divide by zero. The calibration parameter `stream_thk` changes it channel by channel ([`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cal_parm_select.f90#L1101-L1106)).
