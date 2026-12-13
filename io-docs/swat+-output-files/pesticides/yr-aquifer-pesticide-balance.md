---
description: "Calendar year on the reporting date in aquifer pesticide files."
---

# yr

**Code reference:** `time%yrc` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L21); [aquifer writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_pesticide_output.f90#L34-L38)).

Four-digit calendar year of the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (year).

Warm-up years (`time%yrs <= pco%nyskip`) are skipped before accumulation and output ([`command.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L443)). Monthly and yearly rows report the year of the completed period; average-annual rows report the final simulation year (`time%end_sim == 1`).

[Back to schema](aquifer-pesticide-balance.md).
