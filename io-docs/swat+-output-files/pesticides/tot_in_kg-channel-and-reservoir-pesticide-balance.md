---
description: "Total incoming routed pesticide mass entering a channel or reservoir (kg)."
---

# tot_in_kg

**Code reference:** `chpst_d(j)%pest(ipest)%tot_in` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L11); [channel assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L441-L443); [reservoir assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L39-L49)).

Daily incoming routed pesticide mass from upstream hydrographs (`obcs(icmd)%hin(1)%pest(ipest)`), excluding existing water and benthic storage. Reservoirs with remaining volume $\le 1\;\text{m}^3$ skip `res_pest` and can retain a prior day's value, and basin files sum across individual channels or reservoirs—including internal transfers between basin objects ([basin channel sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_ch_pest_output.f90#L29-L31); [basin reservoir sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_res_pest_output.f90#L29-L31)).

**Unit:** `kg`.

Monthly, yearly, and average-annual values follow the channel and reservoir scaling rules in [reporting periods](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods): `chpest_ave` (`//`) multiplies all channel fields by calendar month days in `_mon` and by `time%day_end_yr` in `_yr`, cancels `/ time%yrs_prt` in `channel_pest_aa`, and multiplies by `time%days_prt / time%yrs_prt` in `basin_ch_pest_aa`; `respest_ave` leaves reservoir sums unscaled, while both writers carry unreset yearly accumulators across years and omit any trailing partial month ([channel operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L122-L140); [reservoir operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pesticide_module.f90#L118-L136)).

[Back to schema](channel-reservoir-pesticide-balance.md).
