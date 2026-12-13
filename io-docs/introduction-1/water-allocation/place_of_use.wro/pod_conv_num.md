---
description: "POD conveyance object number"
---

# conv_num (POD)

**Code reference:** `pou(ipou)%pod(ipod)%conv_num` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L20), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L95-L98)).

Integer index of the conveyance object (pipe or pump; default: `0`). It is only read in [`wallo_transfer.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_transfer.f90#L23), which is commented out at [`wallo_return.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_return.f90#L21) and never called in SWAT+ dev (`9ad57fee`).
