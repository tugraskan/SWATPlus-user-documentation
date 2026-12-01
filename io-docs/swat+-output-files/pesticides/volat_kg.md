---
description: "Pesticide mass lost by volatilization from the channel or reservoir water surface (kg)."
---

# volat_kg

**Code reference:** `chpst_d(j)%pest(ipest)%volat` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L16); [channel volatilization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L144-L150); [reservoir volatilization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L90-L97)).

Volatilization loss of dissolved pesticide from the water column. In [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L144-L150), channel volatilization scales by `tday` and is capped at dissolved water mass `frsol * chpstmass`; in [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L90-L97), reservoir volatilization uses a full day (`tday = 1`) and caps at total water mass `tpest1`:

$$
M_{\text{volat,ch}} = \min\!\left(f_{\text{sol}}\,M_w,\;v_{\text{vol}}\,f_{\text{sol}}\,M_w\,\frac{t_{\text{day}}}{d}\right), \qquad M_{\text{volat,res}} = \min\!\left(M_w,\;v_{\text{vol}}\,f_{d1}\,M_w\,\frac{1}{d}\right)
$$

where $v_{\text{vol}}$ is the volatilization rate (`pestdb%aq_volat`, `m/day`), $f_{\text{sol}}$ (or $f_{d1}$) is the water dissolved fraction, $M_w$ is post-reaction water pesticide mass (`kg`), $t_{\text{day}} = \min(1, t_{\text{rt}}/24)$, and $d$ is reach or reservoir depth (`m`, $\ge 0.01\;\text{m}$ in channels).

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
