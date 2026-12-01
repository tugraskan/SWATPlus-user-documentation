---
description: "Sorbed pesticide mass exported from a channel or reservoir (kg)."
---

# sor_out_kg

**Code reference:** `chpst_d(j)%pest(ipest)%sor_out` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L13); [channel split](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L447-L457); [reservoir release](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L181-L190)).

Sorbed (particulate) pesticide mass leaving the channel or reservoir on the day. In [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L451-L457), `sor_out_kg` takes the complement $(1 - f_{\text{sol}})\,M_{\text{out}}$ (`0.` when incoming sediment $\le 10^{-12}\;\text{t}$ or total water volume $\le 10^{-6}\;\text{m}^3$). In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L181-L190), sorbed export uses the water-column mass remaining after dissolved export $M_w' = M_w - M_{\text{sol,out}}$:

$$
M_{\text{sor,out}} = \min\!\left(M_w',\;M_w'\,f_{p1}\,\frac{Q_{\text{out}}}{V_{\text{rem}}}\right)
$$

where $f_{p1} = 1 - f_{d1}$ is the sorbed fraction in reservoir water, $Q_{\text{out}}$ is release volume (`ht2%flo`, `m3`), and $V_{\text{rem}}$ is remaining reservoir storage (`res(jres)%flo`, `m3`).

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
