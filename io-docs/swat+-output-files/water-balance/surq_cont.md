---
description: "Surface runoff used for destination diagnostics"
---

# surq_cont

**Code reference:** `bwb_d%surq_cont` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L17)).

The full-HRU writer reports `surfq(j)`, the surface runoff variable used to estimate destination depths (`surq_cha`, `surq_res`, `surq_ls`). The outgoing surface hydrograph uses the lagged `qday` value documented under [surq_gen](surq_gen.md). HRU-LTE sets `surq_cont` to zero. Monthly and yearly rows sum daily values; `_aa` divides by `time%yrs_prt`. [full HRU](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L751), [hydrograph value](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L62-L66), [HRU-LTE](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L380).

**Unit:** mm (mm/yr for `_aa`, printed as `mm`).

[Back to the output table](README.md).
