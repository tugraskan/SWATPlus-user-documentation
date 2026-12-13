---
description: "Fraction of each mineral in the cell"
---

# fract(m)

**Code reference:** `gwsol_minl_state(i)%fract(m)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L524), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1740)).

Fraction of the cell occupied by each salt mineral, one value per mineral, for an unstructured grid ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1737-L1741)). *(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).* The mineral reaction routine is empty in this source.
