---
description: "Pesticide mass buried from the active benthic sediment layer (kg)."
---

# bury_benth_kg

**Code reference:** `chpst_d(j)%pest(ipest)%bury` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L22); [channel burial](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L193-L199); [reservoir burial](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L163-L170)).

Pesticide mass permanently removed from the active benthic sediment layer by burial, computed identically in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L193-L199) and [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L163-L170) and capped at remaining active benthic mass $M_b$:

$$
M_{\text{bury}} = \min\!\left(M_b,\;\frac{v_{\text{bury}}\,M_b}{d_{\text{ben}}}\right)
$$

where $M_{\text{bury}}$ is daily buried pesticide mass (`bury_benth_kg`, `kg`), $v_{\text{bury}}$ is the burial velocity (`pestdb%ben_bury`, `m/day`), $M_b$ is active benthic pesticide mass prior to burial (`kg`), and $d_{\text{ben}}$ is the active sediment layer thickness (`pestdb%ben_act_dep`, `m`).

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
