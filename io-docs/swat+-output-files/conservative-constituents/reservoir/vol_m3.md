---
description: "Volume of water stored in reservoir"
---

# vol_m3

**Code reference:** `rescs_d(j)%cs(1)%volm` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L56)).

**Printed header value:** `vol_m3` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_module.f90#L97)). The daily legend line reads `vol_m3:      m3       volume of water stored in reservoir` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L618)).

This is a single value at the end of each row. It is taken from the first constituent slot, `cs(1)`, and is not repeated for the other constituents. When `res(jres)%flo > 1.` m³, `res_cs` sets it to `res(jres)%flo`; neither `res_cs` on entry nor `cs_balance` clears `volm`, so when `res(jres)%flo <= 1.` m³ it can retain the previous active day's volume. Monthly and yearly outputs divide daily sums by calendar month length and `time%day_end_yr` (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`, leaving `_aa` values as sums of daily volumes per configured year. CSV copies write the same value with `G0.6` formatting. [Entry reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L44-L56), [volume assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L142), [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L96), [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L166), [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L230)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** m3.

[Back to the output table](../reservoir.md).
