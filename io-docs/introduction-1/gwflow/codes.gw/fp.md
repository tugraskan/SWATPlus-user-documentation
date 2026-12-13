---
description: "Floodplain exchange from floodplain.gw (1 = on)"
---

# fp

**Code reference:** `gw_fp_flag` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L300), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L248)).

1 turns the process on; 0 (or a missing setting) leaves it off. When on and [floodplain.gw](../floodplain.gw/README.md) exists, floodplain cells exchange water with a channel on days when the channel overtops its banks. If the file is missing, SWAT+ writes a message and sets the setting to 0 ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1162-L1217)).
