---
description: "Surface runoff routed to landscape objects"
---

# surq_ls

**Code reference:** `bwb_d%surq_ls` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L34)).

Diagnostic depth of full-HRU surface runoff `surfq(j)` attributed to landscape receivers (`"hru"`, `"ru"`, or `"hlt"`) by summing `surfq(j) * ob(iob_out)%frac_out(iout)` across outgoing `"sur"` and `"tot"` connections (using `ob(iob)%ru(1)` when `ob(iob)%ru_tot > 0`). HRU-LTE leaves this field at zero. Monthly and yearly rows sum daily values; `_aa` divides by `time%yrs_prt`. [Destination attribution](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L671-L729).

**Unit:** mm (mm/yr for `_aa`, printed as `mm`).

[Back to the output table](README.md).
