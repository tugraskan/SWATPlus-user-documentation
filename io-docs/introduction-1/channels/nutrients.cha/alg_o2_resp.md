---
description: Oxygen uptake rate per unit of algal respiration
---

# alg\_o2\_resp

**Code reference:** `ch_nut(ich)%ai4` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L142)).

Mass of oxygen consumed per unit mass of algal respiration (`mg O2/mg alg`, default `2.0`, range `1.60–2.30`). In [`ch_read_nut.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_nut.f90#L68), values `<= 0.` are replaced with `2.0`.

In [`ch_watqual4.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_watqual4.f90#L222-L225), `alg_m1` and `alg_m` are evaluated identically so `alg_m2 = 0`, and `alg_m_o2` ([`ch_watqual4.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_watqual4.f90#L281)) is omitted from `factm` at [`ch_watqual4.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_watqual4.f90#L287). From source reading at `5d5a7a53`, `alg_o2_resp` does not affect simulated dissolved oxygen.
