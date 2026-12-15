---
description: "Die-off factor for persistent bacteria on foliage"
---

# do_plnt

**Code reference:** `path_db(ibac)%do_plnt` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pathogen_data_module.f90#L14)).

Die-off rate (1/day at 20 °C) on foliage. The net rate is `do_plnt − gr_plnt` ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_ls_process.f90#L47-L54)).
