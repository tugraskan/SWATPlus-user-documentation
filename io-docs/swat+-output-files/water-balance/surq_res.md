---
description: "Surface runoff routed to reservoirs"
---

# surq_res

**Code reference:** `bwb_d%surq_res` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L33)).

Diagnostic depth of full-HRU surface runoff `surfq(j)` attributed to reservoir (`"res"`) receivers by summing `surfq(j) * ob(iob_out)%frac_out(iout)` across outgoing `"sur"` and `"tot"` connections (using `ob(iob)%ru(1)` when `ob(iob)%ru_tot > 0`). HRU-LTE leaves this field at zero. Monthly and yearly rows sum daily values; `_aa` divides by `time%yrs_prt`. [Destination attribution](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L671-L707).

**Unit:** mm (mm/yr for `_aa`, printed as `mm`).

[Back to the output table](README.md).
