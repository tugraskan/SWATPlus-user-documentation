---
description: "Crop, fertilizer, or pesticide name associated with the operation"
---

# crop/fert/pest

**Code reference:** `mgt%op_char` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operations_module.f90#L165)) and operation-specific identifiers.

Crop, fertilizer, or pesticide name associated with the operation. Depending on the operation path, writers populate this column from `mgt%op_char`, `d_tbl%act(iac)%name` or `option`, `pldb%plantnm`, `tilldb%tillnm`, `irrop_db%name`, `fertdb(ifrt)%fertnm` ([`mallo_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mallo_control.f90#L70)), or `"WATER ALLO"` ([`wallo_pou_deliv.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_pou_deliv.f90#L84)). See [Management operation records](operation-records.md) for caveats where `mgt%op_char`, index `0`, or spaces in `"WATER ALLO"` affect this column.

This field has no physical unit in the output table.

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
