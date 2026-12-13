---
description: "Day of month on the reporting date in aquifer pesticide files."
---

# day

**Code reference:** `time%day_mo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L25); [aquifer writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_pesticide_output.f90#L34-L38)).

Day of the calendar month (`1–31`) on the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (day of month).

Records the simulation date when the row is emitted: daily print step (`_day`), month end (`_mon`), year end (`_yr`), or final simulation day (`_aa`) ([aquifer writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_pesticide_output.f90#L34-L99)).

[Back to schema](aquifer-pesticide-balance.md).
