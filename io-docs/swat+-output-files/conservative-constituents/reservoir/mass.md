---
description: "Mass stored in reservoir"
---

# seo4_mass, seo3_mass, born_mass

**Code reference:** `rescs_d(j)%cs(ics)%mass` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L54)).

**Printed header value:** `seo4_mass`, `seo3_mass`, `born_mass` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_module.f90#L91-L93)). The daily legend line reads `mass:        kg       mass stored in reservoir` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L616)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. When `res(jres)%flo > 1.` m³, `res_cs` records the end-of-day stored mass `cs_mass_beg + (cs_inflow - cs_outflow - cs_seep - cs_settle - cs_rctn + cs_prod)` (and resets `mass` to `0.` on entry when `res(jres)%flo <= 1.`). Monthly and yearly outputs divide daily sums by calendar month length and `time%day_end_yr` (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`, leaving `_aa` values as sums of daily masses per configured year. CSV copies write the same values with `G0.6` formatting. [Entry reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L51-L56), [mass calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L126-L140), [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L91-L95), [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L161-L165), [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L227)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg.

[Back to the output table](../reservoir.md).
