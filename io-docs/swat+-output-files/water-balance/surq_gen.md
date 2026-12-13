---
description: "Lagged runoff for full HRUs and model runoff for HRU-LTEs"
---

# surq_gen

**Code reference:** `bwb_d%surq_gen` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_landscape_module.f90#L9)).

The full-HRU writer reports `qday`, the runoff released after surface lag in `sq_surfst` (which overwrites the earlier addition of `wet_outflow` to `qday`). The outgoing surface hydrograph multiplies `qday` by HRU area and the depth-to-volume factor. HRU-LTE writes its daily `runoff` value. Monthly and yearly rows sum daily values; `_aa` divides by `time%yrs_prt`. [surface lag](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sq_surfst.f90#L45-L69), [HRU output assignment](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_control.f90#L736), [outgoing hydrograph](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_hyds.f90#L62-L66), [HRU-LTE assignment](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_control.f90#L372).

**Unit:** mm (mm/yr for `_aa`, printed as `mm`).

[Back to the output table](README.md).
