---
description: Carbon routine
---

# carbon

**Code reference:** `bsn_cc%cswat` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_module.f90#L44), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_read_cc.f90#L24)).

Selects the soil organic carbon and residue decomposition routine in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_control.f90#L388-L404) (struct default `0`). In SWAT+ dev (`9ad57fee`), option `1` (C-FARM) is reserved and not implemented; only `0` and `2` execute.

| Code | Option |
| ---- | ------ |
| 0 | Static soil carbon (standard mineralization routines) |
| 1 | C-FARM one carbon pool model (reserved, not implemented in dev `9ad57fee`) |
| 2 | Dynamic CENTURY/SWAT-C model |

When `carbon = 2`, SWAT+ requires [**carbon.bsn**](../../carbon/carbon.bsn/) ([`carbon_bsn_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/carbon_bsn_read.f90#L47-L55)) and uses [idc\_till](idc_till.md) to select the tillage mixing formulation.
