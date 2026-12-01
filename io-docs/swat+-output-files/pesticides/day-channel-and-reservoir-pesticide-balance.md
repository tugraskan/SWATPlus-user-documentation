---
description: "Day of month on the reporting date in channel and reservoir pesticide files."
---

# day

**Code reference:** `time%day_mo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L25); [channel writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cha_pesticide_output.f90#L36-L40)).

Day of the calendar month (`1–31`) on the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (day of month).

Records the simulation date when the row is emitted: daily print step (`_day`), month end (`_mon`), year end (`_yr`), or final simulation day (`_aa`) ([reservoir writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pesticide_output.f90#L33-L92)).

[Back to schema](channel-reservoir-pesticide-balance.md).
