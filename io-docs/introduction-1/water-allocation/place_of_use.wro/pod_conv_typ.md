---
description: "POD conveyance type"
---

# conv_typ (POD)

**Code reference:** `pou(ipou)%pod(ipod)%conv_typ` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L19), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L95-L98)).

10-character conveyance type (`pipe` or `pump`; default: `""`). It is only checked in [`wallo_transfer.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_transfer.f90#L24) (where the `pump` branch is empty), and the call to `wallo_transfer` in [`wallo_return.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_return.f90#L21) is commented out in SWAT+ dev (`9ad57fee`), so conveyance losses are not applied during simulation.
