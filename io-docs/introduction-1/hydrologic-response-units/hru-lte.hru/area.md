---
description: HRU-lte drainage area
---

# area

**Code reference:** `hlt_db(i)%dakm2` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_module.f90#L11)).

Drainage area in km². SWAT+ dev (`5d5a7a53`) converts HRU-lte water and sediment amounts with the object area from `hru-lte.con`, not with this value ([`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_control.f90#L351-L353)). This field is used in calibration output and in the fallback calculation for [t\_conc](t_conc.md) ([`hru_lte_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_read.f90#L247-L253)).
