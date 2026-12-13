---
description: "First operation-specific value in full-prefix rows"
---

# op_var

**Code reference:** `operation-specific value` ([writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/actions.f90#L155-L159)).

For rows that write the full common prefix, this is the first operation-specific value (position 14). For example, the [irrigation write](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/actions.f90#L155-L159) supplies `irrig(j)%applied`, the [fertilizer write](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/actions.f90#L378-L391) supplies `frt_kg`, and planting/harvest/tillage/pesticide/CN/drain rows write LAI, yield, mixing efficiency, pesticide rate, curve number, or drain depth. See [Management operation records](operation-records.md) for the exact variable in every operation. The printed heading does not imply a variable-name label. There is no single value declaration for every operation.

**Unit:** operation-dependent; the printed units row uses `---`. Short rows and the expanded residue-record write can shift values relative to the nominal header; consult the [family warning](README.md) before assigning this position a meaning.

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
