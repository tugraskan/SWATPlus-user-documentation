---
description: HRU-LTE water balance soft-calibration switch.
---

# hyd\_hrulte

**Code reference:** `cal_codes%hyd_hrul` ([read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calsoft_read_codes.f90#L34), [dispatch](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calsoft_control.f90#L63)).

Enables (`"y"`) or disables (`"n"`, struct default) water-balance soft calibration for simplified HRU-LTE units (`hru-lte.hru`). When `"y"`, SWAT+ accumulates HRU-LTE annual fluxes in [`calsoft_sum_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calsoft_sum_output.f90#L87), averages them in [`calsoft_ave_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calsoft_ave_output.f90#L40), and adjusts `cn2`, `etco`, `perco`, `revapc`, and `cn3_swf` in [`caltsoft_hyd.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/caltsoft_hyd.f90#L53-L767).
