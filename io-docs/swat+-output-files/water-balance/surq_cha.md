---
description: "Surface runoff routed to channels"
---

# surq_cha

**Code reference:** `bwb_d%surq_cha` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L32)).

Diagnostic depth of full-HRU surface runoff `surfq(j)` attributed to channel (`"cha"`) or SWAT-DEG channel (`"sdc"`) receivers by summing `surfq(j) * ob(iob_out)%frac_out(iout)` across outgoing `"sur"` and `"tot"` connections. When the HRU belongs to one or more routing units (`ob(iob)%ru_tot > 0`), `iob_out` uses only the first routing unit (`ob(iob)%ru(1)`). Because this uses unlagged `surfq(j)`, it can differ from the routed surface hydrograph (`qday`). HRU-LTE leaves this field at zero. Monthly and yearly rows sum daily values; `_aa` divides by `time%yrs_prt`. [Destination attribution](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L671-L700).

**Unit:** mm (mm/yr for `_aa`, printed as `mm`).

[Back to the output table](README.md).
