---
description: "Mass settling to bottom of reservoir"
---

# seo4_setl, seo3_setl, born_setl

**Code reference:** `rescs_d(j)%cs(ics)%settle` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L48)).

**Printed header value:** `seo4_setl`, `seo3_setl`, `born_setl` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_module.f90#L73-L75)). The legend line reads `setl:        kg       mass settling to bottom of reservoir` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L610)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. When `res(jres)%flo > 1.` m³, `res_cs` computes settling loss as `(cs_conc_beg / 1000) * v_settle * (res_wat_d(jres)%area_ha * 10000)` using constituent-specific settling velocities from `cs_res` (`v_seo4`, `v_seo3`, `v_born`), capped at remaining `mass_avail` after seepage. Monthly and yearly outputs report totals (omitting an incomplete final month in `_yr` and `_aa`); average-annual output divides by `time%nbyr` rather than `time%yrs_prt`. CSV copies write the same values with `G0.6` formatting. [Settling calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L85-L97), [output store](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L137)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../reservoir.md).
