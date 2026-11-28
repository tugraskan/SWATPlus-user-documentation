---
description: "Coefficient used to calibrate the dew point temperature contribution"
---

# hex_coef1

**Code reference:** `w_temp(ich_temp)%hex_coef1` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_data_module.f90#L181)).

Dimensionless calibration coefficient (struct default `0.75`) intended to multiply dew point temperature in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_temp.f90#L361). Because [`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_read_temp.f90#L50-L55) loads rows into `w_temp(1:)` while [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_temp.f90#L361) reads `w_temp(0)%hex_coef1`, source reading indicates entered values do not affect simulation results at `6f515368` and `aa4179fe`.
