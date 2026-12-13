---
description: "One fraction for all cells"
---

# single_value

**Code reference:** `single_value` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L178), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1729)).

For a structured grid with `read_type` = `single`, one fraction for the whole grid. It is assigned only to a row-by-column array that is never allocated or copied to the cells ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1728-L1730)). *(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).* The mineral reaction routine is empty in this source.
