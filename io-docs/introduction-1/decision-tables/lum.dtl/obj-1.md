---
description: Object type
---

# obj

**Code reference:** `dtbl_lum(i)%act(iac)%ob` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/conditional_module.f90#L18)).

Object-type label for the action. Most actions act on an HRU whatever is entered, and `chan_change` acts on the current channel. [`actions.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/actions.f90#L454-L456) · [`actions.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/actions.f90#L1256-L1260)

`irrigate` uses it to choose the water source whose storage is reduced: `aqu`, `cha` or `sdc`, or `res`, with the source number in [obj_num](obj_num-1.md). Any other label removes water from no source. If the demand exceeds the source storage, nothing is applied. [`actions.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/actions.f90#L286-L342)
