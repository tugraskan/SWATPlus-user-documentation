---
description: "Object type"
---

# obtyp

**Code reference:** `reg_elem(i)%obtyp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L214), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reg_read_elements.f90#L157)).

3-character object type (`character(len=3)`, default `""`). In [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reg_read_elements.f90#L168-L185), `"hru"` selects an HRU and `"lsu"` selects a Landscape Unit.

Note that [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reg_read_elements.f90#L1-L205) is never called in SWAT+ dev (`5d5a7a53`).
