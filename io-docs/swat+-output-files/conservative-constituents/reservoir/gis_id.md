---
description: "GIS ID of the reservoir"
---

# gis_id

**Code reference:** `ob(iob)%gis_id` ([writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_cs_output.f90#L44)).

**Printed header value:** `gis_id` ([header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_cs_module.f90#L63)).

The header record stores the name in a 12-character field with surrounding blanks. The object index is `iob = sp_ob1%res + j - 1`, so `ob(iob)` is the object of the reservoir. [Object index](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_cs_output.f90#L24)

**Type:** integer (format `2i8`). **Unit:** n/a.

[Back to the output table](../reservoir.md).
