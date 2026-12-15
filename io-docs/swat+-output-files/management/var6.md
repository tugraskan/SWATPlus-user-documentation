---
description: "Operation-specific value 6"
---

# var6

**Code reference:** `mgt_hdr%var6` ([header declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_module.f90#L305)).

Operation-specific value 6 (nominal header position 20). At source revision `5d5a7a53`, no `mgt_out.txt` operation writer emits a 20th field; rows end at most at position 19 (`var5`). See [Management operation records](operation-records.md).

**Unit:** operation-dependent (`---` in header).

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

The [family warning](README.md) describes abbreviated management rows and a source write that expands the residue record. Those rows can shift earlier fields; inspect the operation and its [write list](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/actions.f90#L347-L357) before interpreting positions.

[Back to the output table](README.md).
