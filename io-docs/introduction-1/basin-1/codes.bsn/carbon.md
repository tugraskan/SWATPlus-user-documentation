---
description: Carbon routine
---

# carbon

**Code reference:** `bsn_cc%cswat` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_module.f90#L44), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_read_cc.f90#L24)).

Selects the soil organic carbon and residue decomposition routine in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L388-L404) (struct default `0`). In SWAT+ dev (`5d5a7a53`), option `1` (C-FARM) is reserved and not implemented; only `0` and `2` execute.

| Code | Option |
| ---- | ------ |
| 0 | Static soil carbon (standard mineralization routines) |
| 1 | C-FARM one carbon pool model (reserved, not implemented in dev `5d5a7a53`) |
| 2 | Dynamic CENTURY/SWAT-C model |

When `carbon = 2`, SWAT+ requires [**carbon.bsn**](../../carbon/carbon.bsn/) ([`carbon_bsn_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/carbon_bsn_read.f90#L47-L55)) and uses [idc\_till](idc_till.md) to select the tillage mixing formulation.
