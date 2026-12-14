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

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 7:1.4.1–7:1.4.3, 7:1.4.7 Prism-wedge storage and volume recurrence | Direct. The recurrence is applied to volumes per step, then bounded between zero and the available storage. |
| 7:1.4.4–7:1.4.6 Coefficients | Direct, with sub-stepping at initialization, a clamp of the current-inflow weight at zero and renormalization to a sum of one. |
| 7:1.4.8 Interval condition | Upper limit enforced by subdividing the interval; lower limit handled by the clamp. |
| 7:1.4.9–7:1.4.12 Storage time constant | Direct. Wave celerity is 5/3 of Manning velocity at one-tenth and full bankfull depth. |

#### Initialization

**Storage time constants — direct, with geometry caveats.** [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L150-L166) estimates velocity at 0.1 and 1.0 times bankfull depth and converts it to hours with reach length in kilometres. Dividing seconds by 3,600 in equation 7:1.4.10 gives the same conversion.

```fortran
      do i_dep = 1, 2
        if (i_dep == 1) dep = 0.1 * sd_ch(i)%chd
        if (i_dep == 2) dep = sd_ch(i)%chd
        !! c^2=a^2+b^2 - a=dep; a/b=slope; b^2=a^2/slope^2
        p = b + 2. * Sqrt(dep ** 2 * (1. + 1. / (sd_ch(i)%chss ** 2)))
        a = b * dep + dep / sd_ch(i)%chss
        rh = a / p
        vel = Qman(1., rh, sd_ch(i)%chn, sd_ch(i)%chs)
        celerity = vel * 5. / 3.
        if (i_dep == 1) then
          !! 0.1*bankfull storage discharge coef
          sd_ch(i)%stor_dis_01bf = sd_ch(i)%chl / (3.6 * celerity)
        else
          !! bankfull storage discharge coef
          sd_ch(i)%stor_dis_bf = sd_ch(i)%chl / (3.6 * celerity)
        end if
      end do
```

[qman.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L14-L21) uses the rounded exponent 0.6666 and divides by n + 0.001. In the area expression, `a = b * dep + dep / sd_ch(i)%chss` omits a factor of depth in the side-triangle term, and the perimeter uses both the side-slope ratio and its reciprocal, so the hydraulic radius, and therefore the travel times, are affected.

**Weights and substeps — direct.** [basin_prm_default.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L25-L29) replaces values below 1.e-6 with 0.75, 0.25 and 0.20 for `msk_co1`, `msk_co2` and `msk_x`. [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L169-L171) normalizes the two weights and forms the weighted time constant `xkm`:

```fortran
      msk1 = bsn_prm%msk_co1 / (bsn_prm%msk_co1 + bsn_prm%msk_co2)
      msk2 = bsn_prm%msk_co2 / (bsn_prm%msk_co1 + bsn_prm%msk_co2)
      xkm = sd_ch(i)%stor_dis_bf * msk1 + sd_ch(i)%stor_dis_01bf * msk2
```

If the base interval exceeds the stability limit 2 K (1 − X), [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L174-L181) subdivides it:

```fortran
      detmax = 2.* xkm * (1.- bsn_prm%msk_x)
      det = time%dtm / 60.      !hours
      sd_ch(i)%msk%substeps = 1
      
      !! Discretize time interval to meet the stability criterion 
      if (det > detmax) then
        sd_ch(i)%msk%substeps = Int(det / detmax) + 1
      end if
```

**Coefficients — direct, with clamp and renormalization.** Equations 7:1.4.4–7:1.4.6 are evaluated for the subdivided interval, the current-inflow weight is clamped to zero and all three weights are rescaled to sum to one ([sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L194-L204)):

```fortran
        det = det / sd_ch(i)%msk%substeps
        denom = 2. * xkm * (1. - bsn_prm%msk_x) + det
        sd_ch(i)%msk%c1 = (det - 2. * xkm * bsn_prm%msk_x) / denom
        sd_ch(i)%msk%c1 = Max(0., sd_ch(i)%msk%c1)
        sd_ch(i)%msk%c2 = (det + 2. * xkm * bsn_prm%msk_x) / denom
        sd_ch(i)%msk%c3 = (2. * xkm * (1. - bsn_prm%msk_x) - det) / denom
        !! c1+c2+c3 must equal 1
        sumc = sd_ch(i)%msk%c1 + sd_ch(i)%msk%c2 + sd_ch(i)%msk%c3
        sd_ch(i)%msk%c1 = sd_ch(i)%msk%c1 / sumc
        sd_ch(i)%msk%c2 = sd_ch(i)%msk%c2 / sumc
        sd_ch(i)%msk%c3 = sd_ch(i)%msk%c3 / sumc
```

For valid storage times and wedge weights, the upper interval limit is met by subdivision and the lower limit by the clamp.

The seed values for the previous inflow and outflow volumes are set at [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L187-L191). The expression divides a rate by seconds per step, which does not give a volume, and it uses the shared `rcurv` before the channel's initial-depth rating is set in the later loop ([sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L208-L228)).

#### Routing

**Step calculation — direct.** For `bsn_cc%rte == 1`, [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L141-L148) applies the volume recurrence, bounds the routed outflow between zero and the available storage, and saves the current inflow and bounded outflow volumes for the next step or day. If storage is below 1.e-6 m³, routing is skipped and both saved volumes are zeroed ([ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L133-L137)).

```fortran
            outflo = sd_ch(jrch)%msk%c1 * inflo + sd_ch(jrch)%msk%c2 * sd_ch(jrch)%in1_vol +     &
                                                sd_ch(jrch)%msk%c3 * sd_ch(jrch)%out1_vol
            outflo = Min (outflo, tot_stor(jrch)%flo)
            outflo = Max (outflo, 0.)
               
            !! save inflow/outflow volumes for next time step (and day) for Muskingum
            sd_ch(jrch)%in1_vol = inflo
            sd_ch(jrch)%out1_vol = outflo
```

**Inflow and daily execution.** [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L169-L170) calls the shared router, and [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L90-L124) loops over `nsteps`, advancing the base inflow index after each group of `substeps`. Line 119 overwrites the earlier inflow assignment, including the fallback to the daily hydrograph, and the value is assigned only when the incoming hydrograph exceeds 1.e-6 m³. With water in storage and no new inflow, the recurrence can reuse a stale `inflo`, because the local variable is initialized at declaration and not reset on that path.

For a daily time step the router forces both counts to one ([ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L91-L94)). If initialization had subdivided the daily interval, the daily step therefore uses coefficients computed for a shorter interval. The controller assigns the daily inflow to the first inflow slot only when the stored count is already one ([sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L113-L115)), which precedes that reset.

**Channel inputs.** [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L73-L101) copies channel geometry and applies slope and roughness fallbacks. If the calculated bottom width is nonpositive, [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L41) sets it to half the bankfull top width and updates the side-slope ratio before travel times are computed.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Routing method | `bsn_cc%rte` | [rte_cha](../../../introduction-1/basin-1/codes.bsn/rte_cha.md); `1` selects Muskingum |
| Bankfull weight $w_{\text{bf}}$ | `msk1` | [msk_co1](../../../introduction-1/basin-1/parameters.bsn/msk_co1.md), normalized with [msk_co2](../../../introduction-1/basin-1/parameters.bsn/msk_co2.md) |
| Shallow weight $w_{\text{shallow}}$ | `msk2` | [msk_co2](../../../introduction-1/basin-1/parameters.bsn/msk_co2.md), normalized with [msk_co1](../../../introduction-1/basin-1/parameters.bsn/msk_co1.md) |
| Wedge weight $X$ | `bsn_prm%msk_x` | [msk_x](../../../introduction-1/basin-1/parameters.bsn/msk_x.md) |
| Travel times $K_{\text{bf}}$, $K_{\text{shallow}}$ | `stor_dis_bf`, `stor_dis_01bf` | Calculated from the rating-curve geometry (h) |
| Storage time constant $K$ | `xkm` | Calculated result (h) |
| Weights $C_1$, $C_2$, $C_3$ | `sd_ch(i)%msk%c1`, `c2`, `c3` | Calculated at initialization |
| Substeps | `sd_ch(i)%msk%substeps` | Calculated; reset to 1 for daily runs |
| Previous inflow and outflow volumes | `in1_vol`, `out1_vol` | Saved each step (m³) |
| Reach length | `sd_ch(i)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| Slope | `sd_ch(i)%chs` | [slp](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md); values below 1.e-9 become 1.e-6 |
| Roughness | `sd_ch(i)%chn` | [mann](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md); values below 0.01 become 0.01 |
| Bankfull width and depth | `sd_ch(i)%chw`, `sd_ch(i)%chd` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) |
| Side slope | `sd_ch(i)%chss` | [side_slp](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md) |
| Constants | `0.1`, `5. / 3.`, `3.6`, `1.e-6` | Built into the code |

### Changes from SWAT 2009

SWAT+ retains the prism-and-wedge model, the three-term recurrence, and the weighted wave travel time. The SWAT 2009 theory states a two-sided interval condition. SWAT+ subdivides overlong intervals at initialization, clamps the current-inflow coefficient when the interval is too short for a positive value, and bounds the resulting release by the water available. Daily routing can override the initialized subdivision. [SWAT 2009 theoretical documentation, pp. 435–437](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=463)

### Related literature

- Chow, V. T., D. R. Maidment, and L. W. Mays (1988). *Applied Hydrology*. Presents Muskingum routing and the prism-and-wedge interpretation illustrated in Figure 7:1-3.
- Overton, D. E. (1966). *Muskingum flood routing of upland streamflow*. Discusses Muskingum routing for upland streams.
- Cunge, J. A. (1969). *On the subject of a flood propagation computation method (Muskingum method)*. Connects the routing coefficients to flood-wave propagation. [Journal of Hydraulic Research](https://doi.org/10.1080/00221686909500264)
- Kim, N. W., and J. Lee (2009). *Enhancement of the channel routing module in SWAT*. Gives the SWAT Muskingum coefficients and interval condition and discusses intervals outside that range. [Hydrological Processes](https://doi.org/10.1002/hyp.7474)
