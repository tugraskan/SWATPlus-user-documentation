# Muskingum Routing Method

The Muskingum method represents a reach using prism storage and wedge storage. The prism is the volume associated with a uniform cross-section at the current outflow. The wedge accounts for the slope of the water surface associated with the passing flood wave. On the rising limb, inflow exceeds outflow and the wedge adds storage. On the falling limb, outflow exceeds inflow and the wedge reduces storage relative to the prism.

![Figure 7:1-3: Prism and wedge storages in a reach segment (After Chow et al., 1988)](../../../.gitbook/assets/a1.jpg)

$$
V_{\text{stored}} = K q_{\text{out}} + K X (q_{\text{in}} - q_{\text{out}}) \qquad \text{7:1.4.1}
$$

where

- $V_{\text{stored}}$ is reach storage ($\text{m}^3$).
- $K$ is the reach storage time constant ($\text{s}$).
- $X$ is the dimensionless wedge weighting factor.
- $q_{\text{in}}$ is the inflow rate ($\text{m}^3/\text{s}$).
- $q_{\text{out}}$ is the outflow rate ($\text{m}^3/\text{s}$).

Collecting the flow terms gives a storage relation with weights on inflow and outflow.

$$
V_{\text{stored}} = K [X q_{\text{in}} + (1-X) q_{\text{out}}] \qquad \text{7:1.4.2}
$$

where

- $V_{\text{stored}}$ is reach storage ($\text{m}^3$).
- $K$ is the reach storage time constant ($\text{s}$).
- $X$ is the dimensionless inflow weight, conventionally between zero and one-half.
- $q_{\text{in}}$ is the inflow rate ($\text{m}^3/\text{s}$).
- $q_{\text{out}}$ is the outflow rate ($\text{m}^3/\text{s}$).

At $X=0$, outflow alone determines storage, as in a linear reservoir. Increasing $X$ gives inflow more influence and reduces attenuation. With $X=0.5$ and a routing interval equal to the storage time constant, the outflow reproduces inflow with a one-interval delay.

Applying the storage relationship at both endpoints of the interval and using the mean of the endpoint rates for the continuity balance gives a three-term recurrence.

$$
q_{\text{out},2} = C_1 q_{\text{in},2} + C_2 q_{\text{in},1} + C_3 q_{\text{out},1} \qquad \text{7:1.4.3}
$$

where

- $q_{\text{out},2}$ is the ending outflow rate ($\text{m}^3/\text{s}$).
- $q_{\text{in},2}$ is the ending inflow rate ($\text{m}^3/\text{s}$).
- $q_{\text{in},1}$ is the beginning inflow rate ($\text{m}^3/\text{s}$).
- $q_{\text{out},1}$ is the beginning outflow rate ($\text{m}^3/\text{s}$).
- $C_1$, $C_2$, and $C_3$ are dimensionless routing weights.

Multiplying the rate recurrence by a common interval duration gives the volume form used for routing.

$$
V_{\text{out},2} = C_1 V_{\text{in},2} + C_2 V_{\text{in},1} + C_3 V_{\text{out},1} \qquad \text{7:1.4.7}
$$

where

- $V_{\text{out},2}$ is the outflow volume for the current interval ($\text{m}^3$).
- $V_{\text{in},2}$ is the inflow volume for the current interval ($\text{m}^3$).
- $V_{\text{in},1}$ is the inflow volume for the previous interval ($\text{m}^3$).
- $V_{\text{out},1}$ is the outflow volume for the previous interval ($\text{m}^3$).
- $C_1$, $C_2$, and $C_3$ are dimensionless routing weights.

$$
C_1 = \frac{\Delta t - 2 K X}{2 K (1-X) + \Delta t} \qquad \text{7:1.4.4}
$$

where $C_1$ is the dimensionless weight on current inflow, $\Delta t$ is the routing interval ($\text{s}$), $K$ is the reach storage time constant ($\text{s}$), and $X$ is the dimensionless wedge weighting factor.

$$
C_2 = \frac{\Delta t + 2 K X}{2 K (1-X) + \Delta t} \qquad \text{7:1.4.5}
$$

where $C_2$ is the dimensionless weight on previous inflow, $\Delta t$ is the routing interval ($\text{s}$), $K$ is the reach storage time constant ($\text{s}$), and $X$ is the dimensionless wedge weighting factor.

$$
C_3 = \frac{2 K (1-X) - \Delta t}{2 K (1-X) + \Delta t} \qquad \text{7:1.4.6}
$$

where $C_3$ is the dimensionless weight on previous outflow, $\Delta t$ is the routing interval ($\text{s}$), $K$ is the reach storage time constant ($\text{s}$), and $X$ is the dimensionless wedge weighting factor.

The weights sum to one, so steady inflow with outflow already equal to it is reproduced. The strict interval condition makes all three weights positive for the usual positive storage time and wedge weight. At the lower limit the weight on current inflow becomes zero. At the upper limit the weight on previous outflow becomes zero.

$$
2 K X < \Delta t < 2 K (1-X) \qquad \text{7:1.4.8}
$$

where $\Delta t$ is the routing interval ($\text{s}$), $K$ is the reach storage time constant ($\text{s}$), and $X$ is the dimensionless wedge weighting factor.

The reach storage time constant uses estimates at two depths so both shallow and bankfull flow can influence the routing.

$$
K = w_{\text{bf}} K_{\text{bf}} + w_{\text{shallow}} K_{\text{shallow}} \qquad \text{7:1.4.9}
$$

where

- $K$ is the reach storage time constant ($\text{s}$).
- $w_{\text{bf}}$ is the dimensionless bankfull weight.
- $w_{\text{shallow}}$ is the dimensionless shallow-flow weight. The two weights sum to one.
- $K_{\text{bf}}$ is the wave travel time at bankfull depth ($\text{s}$).
- $K_{\text{shallow}}$ is the wave travel time at one-tenth of bankfull depth ($\text{s}$).

At either reference depth, the travel time is the time a disturbance needs to move the length of the reach.

$$
K_d = \frac{1000 L}{c_k} \qquad \text{7:1.4.10}
$$

where $K_d$ is the storage time constant at the reference depth ($\text{s}$), $L$ is reach length ($\text{km}$), and $c_k$ is wave celerity at that depth ($\text{m}/\text{s}$).

Celerity is the change in discharge per unit change in flow cross-section. It describes the speed of a flow disturbance.

$$
c_k = \frac{\mathrm{d}q}{\mathrm{d}A} \qquad \text{7:1.4.11}
$$

where $c_k$ is wave celerity ($\text{m}/\text{s}$), $q$ is discharge ($\text{m}^3/\text{s}$), and $A$ is the flow cross-sectional area ($\text{m}^2$).

The routing approximation takes celerity to be five-thirds of the mean water velocity. This factor follows from Manning flow in a wide rectangular channel with constant slope and roughness, for which hydraulic radius is approximately proportional to flow area.

$$
c_k \approx \frac{5}{3} v \qquad \text{7:1.4.12}
$$

where $c_k$ is wave celerity ($\text{m}/\text{s}$) and $v$ is mean water velocity at the reference depth ($\text{m}/\text{s}$).

### Source Code Implementation

#### Initialization

[`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L127-L171) estimates velocities at `0.1 * chd` and `chd` using `Qman(1., rh, chn, chs)`. It multiplies them by `5. / 3.` and divides reach length in kilometres by `3.6 * celerity` to obtain travel times in hours. Dividing seconds by 3,600 in equation 7:1.4.10 gives this same conversion. [`qman.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L14-L21) uses the rounded hydraulic-radius exponent `0.6666` and divides by `n + 0.001`. The geometry calculation uses both the side-slope ratio and its reciprocal, and `a = b * dep + dep / sd_ch(i)%chss` omits a factor of depth in the side-triangle area. The resulting hydraulic radius affects the estimated wave travel times.

[`basin_prm_default.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L25-L29) replaces values below `1.e-6` with `0.75`, `0.25`, and `0.20` for `msk_co1`, `msk_co2`, and `msk_x`, respectively. [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L168-L204) divides each travel-time weight by their sum and stores the weighted time constant in `xkm`. If the base interval `det = time%dtm / 60.` exceeds `detmax = 2. * xkm * (1. - bsn_prm%msk_x)`, initialization sets `substeps = Int(det / detmax) + 1`. It evaluates equations 7:1.4.4–7:1.4.6 using the resulting subdivided interval, clamps a negative `c1` to zero and renormalizes all three weights. For valid storage times and wedge weights, the initialization applies the upper interval limit through subdivision and handles the lower limit through the coefficient clamp.

The same initialization at lines 187–191 seeds `in1_vol` and `out1_vol` when `nsteps > 0`. The expression at lines 189–190 divides a rate by seconds per step, which does not convert it to a volume. It also uses the shared `rcurv` before the channel's initial-depth rating is set in the later loop of [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L208-L228).

#### Routing

[`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L166-L170) calls the shared router. In [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L90-L124), the loop runs for `nsteps` and advances the base inflow index `irtstep` after each group of `substeps`. Line 119 overwrites the earlier inflow assignment, including the fallback to `ht1%flo`, with `ob(icmd)%tsin(irtstep) / substeps`. That value is assigned only when `ht1%flo > 1.e-6`. With water still in storage and no new inflow, the recurrence can reuse a stale `inflo` because the local is initialized at declaration and never reset on that path.

Daily execution (`time%step == 1`) forces both routing counts to one in [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L90-L101). If initialization had subdivided the daily interval, the runtime step uses coefficients calculated for a shorter interval. Also, the controller assigns the full daily inflow to `tsin(1)` only when the stored count is already one at [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L109-L115), which precedes the router's reset. On the first daily call after subdivision, the fallback assignment therefore cannot recover the daily volume if the array slot differs from it.

For `bsn_cc%rte == 1`, [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L132-L149) applies the volume recurrence, bounds routed outflow between zero and available storage, and saves the current inflow and bounded outflow volumes for the next interval or day. If storage is below `1.e-6` m³, it skips routing and zeros both saved volumes.

```fortran
            outflo = sd_ch(jrch)%msk%c1 * inflo + sd_ch(jrch)%msk%c2 * sd_ch(jrch)%in1_vol +     &
                                                sd_ch(jrch)%msk%c3 * sd_ch(jrch)%out1_vol
            outflo = Min (outflo, tot_stor(jrch)%flo)
            outflo = Max (outflo, 0.)
               
            !! save inflow/outflow volumes for next time step (and day) for Muskingum
            sd_ch(jrch)%in1_vol = inflo
            sd_ch(jrch)%out1_vol = outflo
```

[`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L73-L101) copies channel geometry and applies slope and roughness fallbacks. If the calculated bottom width is nonpositive, [`sd_rating_curve.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L41) sets it to half the bankfull top width and updates the channel side-slope ratio before Muskingum travel times are computed.

| Input | How SWAT+ uses it |
| --- | --- |
| [`rte_cha`](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) | Selects Muskingum with `1`. |
| [`msk_co1`](../../../introduction-1/basin-1/parameters.bsn/msk_co1.md) | Weight on the wave travel time at bankfull depth, normalized with `msk_co2`. |
| [`msk_co2`](../../../introduction-1/basin-1/parameters.bsn/msk_co2.md) | Weight on the wave travel time at one-tenth bankfull depth, normalized with `msk_co1`. |
| [`msk_x`](../../../introduction-1/basin-1/parameters.bsn/msk_x.md) | Wedge weight used to compute the substep threshold and routing coefficients. |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length in kilometres. |
| [`slp`](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md) | Longitudinal slope used in Manning velocity. Values below `1.e-9` are replaced with `1.e-6`. |
| [`mann`](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md) | Manning roughness for the main channel. Values below `0.01` are raised to `0.01`. |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Top width at bankfull depth, used to derive bottom width. |
| [`dp`](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) | Bankfull depth, which sets the reference depths for the geometry. |
| [`side_slp`](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md) | Channel side-slope ratio used in section geometry, subject to the bottom-width fallback described above. |

### Changes from SWAT 2009

SWAT+ retains the prism-and-wedge model, the three-term recurrence, and the weighted wave travel time. The SWAT 2009 theory states a two-sided interval condition. SWAT+ subdivides overlong intervals at initialization, clamps the current-inflow coefficient when the interval is too short for a positive value, and bounds the resulting release by the water available. Daily routing can override the initialized subdivision. [SWAT 2009 theoretical documentation, pp. 435–437](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=463)

### Related literature

- Chow, V. T., D. R. Maidment, and L. W. Mays (1988). *Applied Hydrology*. Presents Muskingum routing and the prism-and-wedge interpretation illustrated in Figure 7:1-3.
- Overton, D. E. (1966). *Muskingum flood routing of upland streamflow*. Discusses Muskingum routing for upland streams.
- Cunge, J. A. (1969). *On the subject of a flood propagation computation method (Muskingum method)*. Connects the routing coefficients to flood-wave propagation. [Journal of Hydraulic Research](https://doi.org/10.1080/00221686909500264)
