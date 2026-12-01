---
description: "Pesticide reaction loss in benthic sediment of a channel or reservoir (kg)."
---

# react_benth_kg

**Code reference:** `chpst_d(j)%pest(ipest)%react_bot` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L20); [channel benthic reaction](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L216-L225); [reservoir benthic reaction](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L146-L150)).

First-order chemical or biological degradation loss from benthic sediment (`M_b,0 > 1.e-12` kg). In [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L218-L225), when `bsn_prm%temp_decay == 1` channel benthic decay adjusts `ben_hlife` using `temp_wat` via [`pest_tempdecay_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_tempdecay_module.f90#L32-L36) (otherwise using `pestcp%decay_b`), without `tday` scaling; in [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L146-L150), reservoir benthic decay always uses `pestcp%decay_b`:

$$
R_{\text{benth}} = M_{b,0}\,(1 - k_{b,T})
$$

where $R_{\text{benth}}$ is benthic reaction loss (`react_benth_kg`, `kg`), $M_{b,0}$ is pre-decay benthic pesticide mass (`kg`), and $k_{b,T}$ is the daily benthic survival fraction (`decay_temp_adjust(ben_hlife, temp_wat)` in channels when `temp_decay == 1`, or `pestcp%decay_b`).

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
