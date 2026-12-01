---
description: "Concentration in reservoir water"
---

# seo4_conc, seo3_conc, born_conc

**Code reference:** `rescs_d(j)%cs(ics)%conc` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L55)).

**Printed header value:** `seo4_conc`, `seo3_conc`, `born_conc` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_module.f90#L94-L96)). The daily legend line reads `conc:        g/m3     concentration in reservoir water` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L617)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. When `res(jres)%flo > 1.` m³, `res_cs` records the end-of-day concentration `(cs_mass_end * 1000) / res(jres)%flo` (and resets `conc` to `0.` on entry when `res(jres)%flo <= 1.`). Monthly and yearly outputs divide daily sums by calendar month length and `time%day_end_yr` (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`, leaving `_aa` values as sums of daily concentrations per configured year. CSV copies write the same values with `G0.6` formatting. [Entry reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L52-L56), [concentration calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L127-L141), [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L91-L95), [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L161-L165), [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L228)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** g/m3.

[Back to the output table](../reservoir.md).
