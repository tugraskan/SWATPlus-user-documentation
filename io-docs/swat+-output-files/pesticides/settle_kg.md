---
description: "Sorbed pesticide mass settling from the water column to benthic sediment (kg)."
---

# settle_kg

**Code reference:** `chpst_d(j)%pest(ipest)%settle` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L17); [channel settling](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L153-L160); [reservoir settling](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L100-L109)).

Sorbed pesticide mass transferred from water to the benthic sediment layer by particle settling. In [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L153-L160), channel settling scales by `tday` and caps at sorbed water mass `frsrb * chpstmass`; in [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L100-L109), reservoir settling uses a full day and caps at total remaining water mass `tpest1`:

$$
M_{\text{settle,ch}} = \min\!\left(f_{\text{srb}}\,M_w,\;v_{\text{set}}\,f_{\text{srb}}\,M_w\,\frac{t_{\text{day}}}{d}\right), \qquad M_{\text{settle,res}} = \min\!\left(M_w,\;v_{\text{set}}\,f_{p1}\,M_w\,\frac{1}{d}\right)
$$

where $v_{\text{set}}$ is the settling velocity (`pestdb%aq_settle`, `m/day`), $f_{\text{srb}}$ (or $f_{p1}$) is the water sorbed fraction, $M_w$ is water-column mass after reaction and volatilization (`kg`), $t_{\text{day}} = \min(1, t_{\text{rt}}/24)$, and $d$ is water depth (`m`). Settled mass is subtracted from $M_w$ and added to benthic storage.

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
