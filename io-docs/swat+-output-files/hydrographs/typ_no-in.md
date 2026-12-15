---
description: "ID of the source object"
---

# typ_no

**Code reference:** `ob(icmd)%obtypno_in(iin)` ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydin_output.f90#L20)).

ID of the source object.

This identifier has no physical unit.

The value identifies the connection shown in this row; for connections expanded onto routing-unit members it holds the source property index (`ob(i)%props`), and for legacy `modflow` all-channel expansion it remains `0` ([`hyd_connect.f90#L360-L401`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hyd_connect.f90#L360-L401)). Important: the [yearly CSV write](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydin_output.f90#L56) inserts an extra receiving-object number after `type`, giving 29 values under 28 headings. Use the matching TXT or repair the CSV layout before interpreting later columns.

[Back to the output table](README.md).
