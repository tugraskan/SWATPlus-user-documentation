---
description: "Phosphorus moving from the active mineral pool to the stable mineral pool"
---

# act_sta_p

**Code reference:** `hnb_d(j)%act_sta_p` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L85), [writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)).

**Printed header value:** `act_sta_p` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L371)).

This is the 4th of the 19 values of the nutrient-balance record. It accumulates the signed `roc` transfer across soil layers (positive from active to stable mineral P; negative from stable to active) in `nut_pminrl`, or in `nut_pminrl2` when `sol_P_model = 1`. In `nut_pminrl2`, the diagnostic still adds `roc` even when total mineral P is at least 10,000 mg/kg and soil pool updates are skipped. [Default routine](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_pminrl.f90#L44-L59), [Alternative routine guard](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_pminrl2.f90#L152-L168).

**Type:** real (declared `real`, format `f12.3`). **Unit:** kg P/ha (`_day`, `_mon`, `_yr`); kg P/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
