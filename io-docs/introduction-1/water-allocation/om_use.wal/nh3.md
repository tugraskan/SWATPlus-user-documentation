---
description: "Ammonia-nitrogen concentration"
---

# nh3

**Code reference:** `wuse_om_efflu(iom_use)%nh3` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L41), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/om_use_read.f90#L44)).

Ammonia-nitrogen concentration (`ppm`, equivalent to `mg/L` or `g/m^3`; Fortran struct default: `0.`). Converted to `kg N` in [`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1250):

$$M = \frac{C \cdot Q_{\text{out}}}{1000}$$

where $C$ is `nh3` (`ppm`), $Q_{\text{out}}$ is `outflo_om%flo` (`m^3`), and $M$ is the converted mass (`kg N`).
