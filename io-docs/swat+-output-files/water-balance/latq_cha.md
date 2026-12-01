---
description: "Lateral flow routed to channels"
---

# latq_cha

**Code reference:** `bwb_d%latq_cha` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L35)).

Diagnostic depth of full-HRU lateral soil flow `latq(j)` attributed to channel (`"cha"`) or SWAT-DEG channel (`"sdc"`) receivers by summing `latq(j) * ob(iob_out)%frac_out(iout)` across outgoing `"lat"` and `"tot"` connections (using `ob(iob)%ru(1)` when `ob(iob)%ru_tot > 0`). HRU-LTE leaves this field at zero. Monthly and yearly rows sum daily values; `_aa` divides by `time%yrs_prt`. [Destination attribution](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L671-L701).

**Unit:** mm (mm/yr for `_aa`, printed as `mm`).

[Back to the output table](README.md).
