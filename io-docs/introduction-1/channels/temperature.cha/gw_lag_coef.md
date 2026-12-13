---
description: "Coefficient applied to the groundwater air temperature lag"
---

# gw_lag_coef

**Code reference:** `w_temp(ich_temp)%gw_lag_coef` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/channel_data_module.f90#L180)).

Dimensionless coefficient (struct default `0.75`) intended to scale lagged groundwater air temperature in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_temp.f90#L332). Because [`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_temp.f90#L50-L55) loads rows into `w_temp(1:)` while [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_temp.f90#L198) reads `w_temp(0)%gw_lag_coef`, source reading indicates entered values do not affect simulation results at `9ad57fee`.
