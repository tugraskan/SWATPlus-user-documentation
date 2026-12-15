---
description: Grassed-waterway activation token
---

# flag

**Code reference:** `grwaterway_db(igrwwop)%grwat_i` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operations_module.f90#L49)).

This column is parsed from the input file, but [`structure_set_parms`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/structure_set_parms.f90#L73) unconditionally sets the HRU flag to 1 when the grassed-waterway record is applied. The user-supplied value is therefore ignored; the column serves as a positional placeholder in the file format.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but its value is overridden to 1 by `structure_set_parms` and is not used directly.)*
