---
description: "Water-flow component value in exco_om.exc"
---

# flo

**Code reference:** `exco(ii)%flo` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L34), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/exco_read_om.f90#L59)).

Constant water-flow volume (`m^3`; Fortran default: `0.`). Copied into `ob(iob)%hd(1)` for standalone `exco` objects ([`exco_read_om.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/exco_read_om.f90#L83)), `recall(i)%hd(1,1)` for `type = 4` recalls ([`recall_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read.f90#L188)), and `outflo_om` in water allocation ([`wallo_start_day.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_start_day.f90#L82)). For routing-unit `exco` elements, [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ru_control.f90#L100) scales it by the element delivery ratio:

$$h_{\text{out}} = e_{\text{exco}} \cdot r_{\text{del}}$$

where $h_{\text{out}}$ is the routed water-flow volume ($\text{m}^3$), $e_{\text{exco}}$ is `flo` ($\text{m}^3$), and $r_{\text{del}}$ is the routing-unit element delivery ratio (dimensionless).
