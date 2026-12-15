---
description: "Type of the incoming hydrograph"
---

# hyd_typ

**Code reference:** `ob(icmd)%htyp_in(iin)` ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydin_output.f90#L20)).

Type of the incoming hydrograph.

This identifier has no physical unit.

The value identifies the connection shown in this row. Important: the [yearly CSV write](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydin_output.f90#L55) inserts an extra receiving-object number after `type`, giving 29 values under 28 headings. Use the matching TXT or repair the CSV layout before interpreting later columns.

[Back to the output table](README.md).
