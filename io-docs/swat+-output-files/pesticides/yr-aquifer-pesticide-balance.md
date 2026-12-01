---
description: "Calendar year on the reporting date in aquifer pesticide files."
---

# yr

**Code reference:** `time%yrc` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L21); [aquifer writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L34-L38)).

Four-digit calendar year of the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (year).

Warm-up years (`time%yrs <= pco%nyskip`) are skipped before accumulation and output ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441)). Monthly and yearly rows report the year of the completed period; average-annual rows report the final simulation year (`time%end_sim == 1`).

[Back to schema](aquifer-pesticide-balance.md).
