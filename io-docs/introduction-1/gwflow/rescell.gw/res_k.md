---
description: "Reservoir-bed hydraulic conductivity, m/day"
---

# res_K

**Code reference:** `res_K` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L283), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1104)).

Hydraulic conductivity of the reservoir bed, in m/day, for all reservoirs ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1104), [`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1140)). Exchange is proportional to it; see the formula on the [file page](README.md). The calibration parameter `reservoir_K` changes the global value after it has already been copied to each connection, so calibration has no effect ([`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cal_parm_select.f90#L1115-L1118)). This is listed in `MODEL_ISSUES.md`.
