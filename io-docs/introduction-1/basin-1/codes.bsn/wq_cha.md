---
description: Legacy channel water quality code (read but not used in dev 9ad57fee)
---

# wq\_cha

**Code reference:** `bsn_cc%wq` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_module.f90#L37), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_read_cc.f90#L24)).

Legacy integer control code for channel water quality (struct default `0`). Instream nutrient routing is instead controlled by [qual2e](qual2e.md).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
