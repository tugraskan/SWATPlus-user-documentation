---
description: "Record name"
---

# name

**Code reference:** `reg_elem(i)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L211), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reg_read_elements.f90#L157)).

Name of the landscape region element (`character(len=16)`, default `""`). Note that [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reg_read_elements.f90#L1-L205) is never called in SWAT+ dev (`5d5a7a53`).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
