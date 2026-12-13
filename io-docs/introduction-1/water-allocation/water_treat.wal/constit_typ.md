---
description: "Source type for general constituent concentrations (`const`, `dtbl`, or `recall`)"
---

# constit_typ

**Code reference:** `wtp(iwtp)%conc(lev)%constit_typ` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L135), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_treatment_read.f90#L52-L55)).

6-character source type for general constituent concentrations (`const`, `dtbl`, or `recall`) for the water treatment plant (default: `""`). Only `org_min_typ` and `org_min_name` are crosswalked and evaluated in `9ad57fee`.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
