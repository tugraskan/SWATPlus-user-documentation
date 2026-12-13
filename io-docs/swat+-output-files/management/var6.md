---
description: "Operation-specific value 6"
---

# var6

**Code reference:** `mgt_hdr%var6` ([header declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_module.f90#L305)).

Operation-specific value 6 (nominal header position 20). At source revision `9ad57fee`, no `mgt_out.txt` operation writer emits a 20th field; rows end at most at position 19 (`var5`). See [Management operation records](operation-records.md).

**Unit:** operation-dependent (`---` in header).

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

The [family warning](README.md) describes abbreviated management rows and a source write that expands the residue record. Those rows can shift earlier fields; inspect the operation and its [write list](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/actions.f90#L347-L357) before interpreting positions.

[Back to the output table](README.md).
