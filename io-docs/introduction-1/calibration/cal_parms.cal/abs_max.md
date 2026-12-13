---
description: Absolute maximum parameter value enforced after a calibration change.
---

# abs\_max

**Code reference:** `cal_parms(i)%absmax` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L1-L12), [clamp](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/chg_par.f90#L53)).

Absolute upper bound (struct default `1.e6`) passed from [`cal_conditions.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cal_conditions.f90#L56) into [`chg_par.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/chg_par.f90#L53), which clamps the updated parameter:

$$p_{\text{new}} = \min(p_{\text{new}}, p_{\max})$$

where $p_{\text{new}}$ is the updated parameter value and $p_{\max}$ is `abs_max`.
