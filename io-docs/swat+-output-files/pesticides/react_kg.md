---
description: "First-order pesticide reaction decay loss in the 1-D aquifer (kg)."
---

# react_kg

**Code reference:** `aqupst_d(j)%pest(ipest)%react` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L10); [local temperature](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L55-L59); [decay and diagnostic](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L317-L326)).

Daily degradation loss from the combined aquifer pool (starting storage plus incoming recharge, when `> 1.e-12` kg). When `bsn_prm%temp_decay == 1`, [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L320-L326) calls `decay_temp_adjust(aq_hlife, temp_aqu)` ([Q10 decay](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_tempdecay_module.f90#L32-L36)), where local `temp_aqu` is initialized to `0.` and never updated; otherwise it uses constant `pestcp%decay_a`:

$$
R_{\text{aqu}} = M_{\text{aqu},0}\,(1 - k_{a,T})
$$

where $R_{\text{aqu}}$ is daily reaction loss (`react_kg`, `kg`), $M_{\text{aqu},0}$ is aquifer mass after adding `tot_in` (`kg`), and $k_{a,T}$ is the daily survival factor (`decay_temp_adjust(aq_hlife, 0.0)` if `temp_decay == 1`, else `pestcp%decay_a`).

**Unit:** `kg`.

Monthly and yearly rows report period totals, and average-annual rows divide the accumulated yearly totals by `time%yrs_prt` (omitting any trailing partial month from `_yr` and `_aa`; [operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L102-L125)). Basin files sum across aquifers.

[Back to schema](aquifer-pesticide-balance.md).
