---
description: "Soluble-phosphorus delivery ratio for this named record"
---

# solp

**Code reference:** `dr(ii)%solp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L39), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/dr_read_om.f90#L60)).

Dimensionless delivery-ratio multiplier (`fraction`; Fortran struct default: `0.`) for soluble (mineral) phosphorus mass. During hydrograph scaling in [`hydout_mult`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1402), SWAT+ computes:

$$H_{\text{out}} = H_{\text{in}} \cdot r_{\text{solp}}$$

where $H_{\text{in}}$ is the incoming soluble phosphorus load (`kg P`), $r_{\text{solp}}$ is `dr(ii)%solp`, and $H_{\text{out}}$ is the delivered load (`kg P`). This ratio is applied to Routing Unit elements in [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ru_control.f90#L100) ([elements](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ru_control.f90#L123), excluding recharge at `#L135`) and to standalone `dr` spatial objects in [`command.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L363).
