---
description: "Minimum pathogen concentration applied as a floor in foliage and soil solution calculations"
---

# conc_min

**Code reference:** `path_db(ibac)%conc_min` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pathogen_data_module.f90#L25)).

Floor for the pathogen amount on foliage and in surface soil. It is subtracted after each day's die-off, and the result is not allowed below it ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_ls_process.f90#L50-L64)).
