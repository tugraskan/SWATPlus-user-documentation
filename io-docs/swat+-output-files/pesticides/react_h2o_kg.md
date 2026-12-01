---
description: "Pesticide reaction loss in the channel or reservoir water column (kg)."
---

# react_h2o_kg

**Code reference:** `chpst_d(j)%pest(ipest)%react` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L14); [channel reaction](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L116-L130); [reservoir reaction](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L73-L77)).

First-order chemical or biological degradation loss from the water-column pesticide pool (`M_w,0 > 1.e-12` kg). In [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L116-L130), channel decay scales by flow duration $t_{\text{day}} = \min(1,\,t_{\text{rt}}/24)$ and, when `bsn_prm%temp_decay == 1`, adjusts `aq_hlife` using the flow/storage-weighted water temperature `temp_wat` via [`pest_tempdecay_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_tempdecay_module.f90#L32-L36) (otherwise using `pestcp%decay_a`). In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L73-L77), reservoir decay always applies full-day `pestcp%decay_a` without `tday` or `temp_decay`:

$$
R_{\text{h2o,ch}} = M_{w,0}\,\left(1 - k_{a,T}^{t_{\text{day}}}\right), \qquad R_{\text{h2o,res}} = M_{w,0}\,\left(1 - k_a\right)
$$

where $R_{\text{h2o,ch}}$ and $R_{\text{h2o,res}}$ are daily water reaction losses (`kg`), $M_{w,0}$ is pre-reaction water pesticide mass (`kg`), $k_{a,T}$ is temperature-adjusted (or constant `decay_a`) survival fraction, $t_{\text{day}}$ is reach travel duration fraction (`<= 1`), and $k_a$ is `pestcp%decay_a`. On low-flow channel days when `ch_rtpest` is bypassed, `sd_channel_control3` copies stale scratch values (`chpst%pest%react`) from the previous active channel or day ([scratch copy](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L458)).

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
