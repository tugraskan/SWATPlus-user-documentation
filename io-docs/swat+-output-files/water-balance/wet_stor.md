---
description: "Daily wetland storage; averaged accumulated storage in longer reports"
---

# wet_stor

**Code reference:** `hwb_d(j)%wet_stor` and matching basin/LSU/HRU-LTE components ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L47)).

The daily full-HRU value stores wetland water volume converted to equivalent HRU depth (`wet(j)%flo / (10. * hru(j)%area_ha)`). HRU-LTE leaves this field at zero. The addition operator sums daily values, while [period averaging](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1182) (`//`) divides by calendar month length (`_mon`), `time%day_end_yr` (`_yr`), or `time%days_prt` (`_aa`). Longer reports therefore show period-mean daily storage rather than end-of-period storage. [HRU assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L750), [HRU accumulation and normalization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L102-L111).

**Unit:** mm.

[Back to the output table](README.md).
