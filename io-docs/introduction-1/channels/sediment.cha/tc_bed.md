---
description: "Critical shear stress required to initiate motion of the channel bed"
---

# tc_bed

**Code reference:** `ch_sed(ich)%tc_bed` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L103)).

Critical shear stress required to initiate motion of the channel bed (`N/m2`). Negative values are clamped to `0.` in [`ch_read_sed.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_sed.f90#L61). When `tc_bed <= 1.0e-6`, [`ch_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_initial.f90#L95-L99) estimates it from bed silt + clay percentage and multiplies by `cov2`.
