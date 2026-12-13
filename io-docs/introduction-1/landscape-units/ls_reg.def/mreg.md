---
description: "Number of regions"
---

# mreg

**Code reference:** `mreg` -> `db_mx%lsu_reg` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L21), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L45), [stored](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L98)).

Total number of landscape regions defined in [`ls_reg.def`](README.md) (`integer`, dimensionless, default `0`). In [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L98-L99), `mreg` sets `db_mx%lsu_reg` and controls the region read loop.

Note that [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L1-L205) is never called in SWAT+ dev (`9ad57fee`); during active runs, `db_mx%lsu_reg` is instead set from `water_balance.sft` in [`lcu_read_softcal.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/lcu_read_softcal.f90#L63).
