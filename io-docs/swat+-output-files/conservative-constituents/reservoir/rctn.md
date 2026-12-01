---
description: "Mass consumed due to chemical reaction"
---

# seo4_rctn, seo3_rctn, born_rctn

**Code reference:** `rescs_d(j)%cs(ics)%rctn` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L49)).

**Printed header value:** `seo4_rctn`, `seo3_rctn`, `born_rctn` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_module.f90#L76-L78)). The legend line reads `rctn:        kg       mass consumed due to chemical reaction` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L611)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. When `res(jres)%flo > 1.` m³, `res_cs` computes first-order reaction loss for all three constituents (`theta(k, theta_c, tave) * res(jres)%flo * cs_conc_beg / 1000`), capped at remaining `mass_avail` after settling. For `ics = 1` (`seo4`), the mass consumed is saved to `seo4_convert` and added as selenite production (`prod` for `ics = 2`). Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. [Reaction calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L99-L116), [output store](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L138)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../reservoir.md).
