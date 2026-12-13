---
description: "Management operation name"
---

# operation

**Code reference:** `" FERT-WET"` ([writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/actions.f90#L378-L391)).

Management operation name. Because `mgt_out.txt` uses space-separated list-directed formatting, labels that contain spaces (such as `PADDY IRRIGATION`, `IMPOUND OFF`, `IMPOUND ON`, and `RESET WEIR HEIGHT (m)`) split across multiple whitespace-delimited tokens ([`actions.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/actions.f90#L349)). See [Management operation records](operation-records.md) for the full list of operation labels.

This field has no physical unit in the output table.

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
