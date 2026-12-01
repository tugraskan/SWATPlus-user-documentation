---
description: "Pesticide mass resuspended from benthic sediment into the water column (kg)."
---

# resuspend_kg

**Code reference:** `chpst_d(j)%pest(ipest)%resus` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L18); [channel resuspension](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L163-L170); [reservoir resuspension](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L112-L121)).

Pesticide mass transferred from the benthic sediment layer back into the water column by resuspension, capped at available benthic mass $M_b$. In [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L163-L170), channel resuspension scales by `tday / depth`; in [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L112-L121), reservoir resuspension divides by active benthic layer thickness `ben_act_dep`:

$$
M_{\text{resus,ch}} = \min\!\left(M_b,\;v_{\text{resus}}\,M_b\,\frac{t_{\text{day}}}{d}\right), \qquad M_{\text{resus,res}} = \min\!\left(M_b,\;\frac{v_{\text{resus}}\,M_b}{d_{\text{ben}}}\right)
$$

where $v_{\text{resus}}$ is the resuspension velocity (`pestdb%aq_resus`, `m/day`), $M_b$ is benthic pesticide mass after settling (`kg`), $t_{\text{day}} = \min(1, t_{\text{rt}}/24)$, $d$ is reach depth (`m`), and $d_{\text{ben}}$ is active sediment depth (`pestdb%ben_act_dep`, `m`).

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
