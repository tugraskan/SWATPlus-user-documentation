---
description: "Numeric action applied when this module condition entry is satisfied"
---

# action

**Code reference:** `ctbl(ictbl)%mods(imod)%con(ii)%action` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_conditions_module.f90#L19)).

Daily reservoir outflow volume ($\text{m}^3$/day) assigned directly to `ht2%flo` in [`res_rel_conds.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_rel_conds.f90#L68) when the module condition entry is satisfied. If no entry in the module is satisfied, outflow is set to `0.`.
