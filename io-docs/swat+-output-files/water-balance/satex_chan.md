---
description: "Saturation-excess flow reaching the main channel"
---

# satex_chan

**Code reference:** `bwb_d%satex_chan` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L40)).

Full-HRU saturation-excess depth (`satexq_chan`) released from the saturation-excess routing store `bss_ex(1,j)` using the surface-runoff release fraction `brt(j)`. HRU-LTE leaves this field at zero. Monthly and yearly rows sum daily values; `_aa` divides by `time%yrs_prt`. [Lag release](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L363-L365), [HRU assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L770).

**Unit:** mm (mm/yr for `_aa`, printed as `mm`).

[Back to the output table](README.md).
