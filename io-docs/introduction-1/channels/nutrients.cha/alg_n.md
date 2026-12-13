---
description: Fraction of algal biomass that is nitrogen
---

# alg\_n

**Code reference:** `ch_nut(ich)%ai1` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/channel_data_module.f90#L139)).

Fraction of algal biomass that is nitrogen (`mg N/mg alg`, default `0.08`, range `0.07–0.09`). In [`ch_read_nut.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_nut.f90#L65), values `<= 0.` are replaced with `0.08`.

In [`ch_watqual4.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_watqual4.f90#L229-L230), `ai1` is used to compute intermediate algal nitrogen uptake terms (`alg_no3_m` and `alg_nh4_m`). However, from source reading at `9ad57fee`, the reach ammonia and nitrate updates in [`ch_watqual4.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_watqual4.f90#L293-L310) do not add `alg_nh4_m` or `alg_no3_m`, so `alg_n` does not alter simulated nitrogen concentrations.
