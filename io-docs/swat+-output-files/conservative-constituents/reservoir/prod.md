---
description: "Mass produced due to chemical reaction"
---

# seo4_prod, seo3_prod, born_prod

**Code reference:** `rescs_d(j)%cs(ics)%prod` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L50)).

**Printed header value:** `seo4_prod`, `seo3_prod`, `born_prod` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_module.f90#L79-L81)). The legend line reads `prod:        kg       mass produced due to chemical reaction` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L612)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. When `res(jres)%flo > 1.` m³, `res_cs` sets `prod = seo4_convert` (the mass of selenate consumed by `rctn`) for selenite (`ics = 2`) and `0.` for `seo4` and `boron`. Neither `res_cs` on entry nor `cs_balance` at end of day resets `prod`, so when `res(jres)%flo <= 1.` m³ the `prod` slot can retain the previous active day's value. Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. [Entry reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L44-L56), [production calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L118-L123), [output store](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L139)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../reservoir.md).
