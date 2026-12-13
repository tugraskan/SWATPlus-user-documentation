---
description: "First date value; not used"
---

# jday

**Code reference:** `dum` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_simulate.f90#L28)).

First value of each daily line, normally the day of year. SWAT+ reads it into a placeholder and does not check it ([`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_simulate.f90#L567)); lines are used in order. *(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
