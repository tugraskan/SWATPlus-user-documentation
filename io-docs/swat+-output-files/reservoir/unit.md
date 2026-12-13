---
description: "ID of the object"
---

# unit

**Code reference:** `j` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_output.f90#L11)).

ID of the object.

This field has no physical unit in the output table.

For individual files, this is the reservoir index `j`. Basin files write `ires` after the reservoir loop finishes, so the value is the reservoir count plus one (`sp_ob%res + 1`). [Individual writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_output.f90#L20), [Basin loop and writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_reservoir_output.f90#L21-L39)

[Back to the output table](README.md).
