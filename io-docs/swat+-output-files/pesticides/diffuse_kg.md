---
description: "Signed diffusive pesticide exchange between benthic sediment and the water column (kg)."
---

# diffuse_kg

**Code reference:** `chpst_d(j)%pest(ipest)%difus` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L19); [channel diffusion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L172-L190); [reservoir diffusion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L123-L143)).

Signed daily diffusive transfer between benthic sediment and the water column. Positive values move mass from bed sediment into water; negative values move mass from water into bed sediment. Each routine caps the transfer at the donor compartment's available mass.

In [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L111-L173), channel diffusion uses pore-water fraction $f_{d2} = \text{por}/(\text{por} + K_d\,\rho_{b,\text{ch}})$ without dividing $M_b$ by `ben_act_dep`; in [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L68-L125), reservoir diffusion overwrites $f_{d2}$ with `1. / (0.8 + 0.026 * kd)` and divides benthic mass by `ben_act_dep`:

$$
D_{\text{ch}} = v_{\text{mix}}\,\left(f_{d2}\,M_b - f_{\text{sol}}\,M_w\right)\,\frac{t_{\text{day}}}{d}, \qquad D_{\text{res}} = v_{\text{mix}}\,\left(\frac{f_{d2}\,M_b}{d_{\text{ben}}} - \frac{f_{d1}\,M_w}{d}\right)
$$

where $v_{\text{mix}}$ is the mixing velocity (`aq_mix`, `m/day`), $f_{d2}$ is the benthic dissolved fraction, $f_{\text{sol}}$ (or $f_{d1}$) is the water dissolved fraction, $M_b$ and $M_w$ are benthic and water pesticide masses (`kg`), $d_{\text{ben}}$ is `ben_act_dep` (`m`), $d$ is water depth (`m`), and $t_{\text{day}} = \min(1, t_{\text{rt}}/24)$.

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
