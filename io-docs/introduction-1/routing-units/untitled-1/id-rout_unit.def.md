---
description: Unique ID of the Routing Unit
---

# id (rout\_unit.def)

**Code reference:** `numb` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ru_read_elements.f90#L29), [first read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ru_read_elements.f90#L118), [second read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ru_read_elements.f90#L126)).

SWAT+ main (6f515368) and dev (9ad57fee) read `numb` sequentially for each Routing Unit (`do iru = 1, sp_ob%ru`) but do not use it to select or store the definition. Definitions are associated with Routing Units by row position, so keep the rows in the same order as the Routing Units.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
