---
description: Mineral P concentration in aquifer
---

# sol\_p

**Code reference:** `aqudb(i)%minp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aquifer_module.f90#L12)).

Concentration of soluble mineral phosphorus in the aquifer (mg P/L). Unlike nitrate, this concentration stays fixed for the whole simulation. The daily soluble P load leaving the aquifer is set in [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_1d_control.f90#L174-L175):

$$
P_{\text{out}} = \frac{V_{\text{in}} \times c_{P}}{1000}
$$

where $P_{\text{out}}$ is the soluble P load (kg), $V_{\text{in}}$ is the water entering the aquifer that day (recharge inflow, m³), and $c_{P}$ is _sol\_p_. In SWAT+ dev (5d5a7a53), the groundwater P load therefore scales with the day's recharge inflow volume, not with the computed groundwater flow.
