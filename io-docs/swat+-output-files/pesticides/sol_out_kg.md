---
description: "Dissolved pesticide mass exported from a channel or reservoir (kg)."
---

# sol_out_kg

**Code reference:** `chpst_d(j)%pest(ipest)%sol_out` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L12); [channel split](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L447-L457); [reservoir release](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L172-L190)).

Dissolved pesticide mass leaving the water body on the day. In [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L447-L457), `ch_rtpest` computes total outflow mass $M_{\text{out}} = r_{\text{out}}\,M_w$ and the controller partitions `obcs(icmd)%hd(1)%pest(ipest)` using a recalculated dissolved fraction (`1` if water volume $\le 10^{-6}\;\text{m}^3$ or incoming sediment $\le 10^{-12}\;\text{t}$):

$$
f_{\text{sol}} = \frac{1}{1 + K_d \left(\frac{M_{\text{sed,in}}}{V_{\text{in}} + V_{\text{stor}}}\times 10^6\right) \times 10^{-6}}, \qquad M_{\text{sol,out}} = f_{\text{sol}}\,M_{\text{out}}
$$

where $K_d = K_{\text{oc}}\,C_{\text{oc,ch}}/100$, $M_{\text{sed,in}}$ is incoming sediment (`ht1%sed`, `t`), $V_{\text{in}} + V_{\text{stor}}$ is total water volume (`m3`), and $M_{\text{out}}$ is total routed pesticide outflow (`kg`).

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L172-L179), dissolved export is removed from remaining water mass $M_w$ before sorbed export is computed:

$$
M_{\text{sol,out}} = \min\!\left(M_w,\;M_w\,f_{d1}\,\frac{Q_{\text{out}}}{V_{\text{rem}}}\right)
$$

where $f_{d1}$ is the water-column dissolved fraction, $Q_{\text{out}}$ is outflow volume (`ht2%flo`, `m3`), and $V_{\text{rem}}$ is remaining reservoir storage volume (`res(jres)%flo`, `m3`).

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
