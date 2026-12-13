---
description: "Specified pumping from pumpex.gw (1 = on)"
---

# pumpex

**Code reference:** `gw_pumpex_flag` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L255), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L244)).

1 turns the process on; 0 (or a missing setting) leaves it off. When on and [pumpex.gw](../pumpex.gw/README.md) exists, the pumping periods in that file are applied. If the file is missing, a message is written to the GWFlow record file and no pumping is simulated ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L938-L1002)). Irrigation pumping from groundwater does not depend on this setting.
