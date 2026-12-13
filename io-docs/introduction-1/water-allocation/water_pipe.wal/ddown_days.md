---
description: "Number of days to draw down storage to zero"
---

# ddown_days

**Code reference:** `pipe(ipipe)%ddown_days` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L182), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_pipe_read.f90#L46,L52)).

Number of days to draw down pipe storage to zero (`days`; uninitialized in the derived-type definition).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
