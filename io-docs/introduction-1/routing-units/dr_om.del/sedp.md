---
description: "Organic-phosphorus delivery ratio for this named record"
---

# sedp

**Code reference:** `dr(ii)%sedp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L37), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/dr_read_om.f90#L60)).

Dimensionless delivery-ratio multiplier (`fraction`; Fortran struct default: `0.`) for organic phosphorus mass. During hydrograph scaling in [`hydout_mult`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L1400), SWAT+ computes:

$$H_{\text{out}} = H_{\text{in}} \cdot r_{\text{sedp}}$$

where $H_{\text{in}}$ is the incoming organic phosphorus load (`kg P`), $r_{\text{sedp}}$ is `dr(ii)%sedp`, and $H_{\text{out}}$ is the delivered load (`kg P`). This ratio is applied to Routing Unit elements in [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ru_control.f90#L100) ([elements](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ru_control.f90#L123), excluding recharge at `#L135`) and to standalone `dr` spatial objects in [`command.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L363).
