# Muskingum Routing Method

The Muskingum method represents a reach using prism storage and wedge storage. The prism is the volume associated with a uniform cross-section at the current outflow. The wedge accounts for the slope of the water surface associated with the passing flood wave. On the rising limb, inflow exceeds outflow and the wedge adds storage. On the falling limb, outflow exceeds inflow and the wedge reduces storage relative to the prism.

![Figure 7:1-3: Prism and wedge storages in a reach segment (After Chow et al., 1988)](../../../.gitbook/assets/a1.jpg)

$$
V_{\text{stored}} = K q_{\text{out}} + K X (q_{\text{in}} - q_{\text{out}}) \qquad \text{7:1.4.1}
$$

where

- $V_{\text{stored}}$ is reach storage (m³).
- $K$ is the reach storage time constant (s).
- $X$ is the dimensionless wedge weighting factor.
- $q_{\text{in}}$ is the inflow rate (m³/s).
- $q_{\text{out}}$ is the outflow rate (m³/s).

Collected by flow, this is $K\,[X q_{\text{in}} + (1-X) q_{\text{out}}]$, so $X$ sets how much weight inflow carries compared with outflow.

At $X=0$, outflow alone determines storage, as in a linear reservoir. Increasing $X$ gives inflow more influence and reduces attenuation. With $X=0.5$ and a routing interval equal to the storage time constant, the outflow reproduces inflow with a one-interval delay.

Applying the storage relationship at both ends of an interval, and using the mean of the endpoint rates in the continuity balance, gives outflow as a weighted sum of the current inflow, the previous inflow, and the previous outflow. Written as volumes over a common interval, this is the form used for routing:

$$
V_{\text{out},2} = C_1 V_{\text{in},2} + C_2 V_{\text{in},1} + C_3 V_{\text{out},1} \qquad \text{7:1.4.7}
$$

where

- $V_{\text{out},2}$ is the outflow volume for the current interval (m³).
- $V_{\text{in},2}$ is the inflow volume for the current interval (m³).
- $V_{\text{in},1}$ is the inflow volume for the previous interval (m³).
- $V_{\text{out},1}$ is the outflow volume for the previous interval (m³).
- $C_1$, $C_2$, and $C_3$ are dimensionless routing weights.

$$
C_1 = \frac{\Delta t - 2 K X}{2 K (1-X) + \Delta t} \qquad \text{7:1.4.4}
$$

where:

- $C_1$ is the dimensionless weight on current inflow.
- $\Delta t$ is the routing interval (s).
- $K$ is the reach storage time constant (s).
- $X$ is the dimensionless wedge weighting factor.

$$
C_2 = \frac{\Delta t + 2 K X}{2 K (1-X) + \Delta t} \qquad \text{7:1.4.5}
$$

where:

- $C_2$ is the dimensionless weight on previous inflow.
- $\Delta t$ is the routing interval (s).
- $K$ is the reach storage time constant (s).
- $X$ is the dimensionless wedge weighting factor.

$$
C_3 = \frac{2 K (1-X) - \Delta t}{2 K (1-X) + \Delta t} \qquad \text{7:1.4.6}
$$

where:

- $C_3$ is the dimensionless weight on previous outflow.
- $\Delta t$ is the routing interval (s).
- $K$ is the reach storage time constant (s).
- $X$ is the dimensionless wedge weighting factor.

The weights sum to one, so steady inflow with outflow already equal to it is reproduced. The strict interval condition makes all three weights positive for the usual positive storage time and wedge weight. At the lower limit the weight on current inflow becomes zero. At the upper limit the weight on previous outflow becomes zero.

$$
2 K X < \Delta t < 2 K (1-X) \qquad \text{7:1.4.8}
$$

where:

- $\Delta t$ is the routing interval (s).
- $K$ is the reach storage time constant (s).
- $X$ is the dimensionless wedge weighting factor.

The reach storage time constant uses estimates at two depths so both shallow and bankfull flow can influence the routing.

$$
K = w_{\text{bf}} K_{\text{bf}} + w_{\text{shallow}} K_{\text{shallow}} \qquad \text{7:1.4.9}
$$

where

- $K$ is the reach storage time constant (s).
- $w_{\text{bf}}$ is the dimensionless bankfull weight.
- $w_{\text{shallow}}$ is the dimensionless shallow-flow weight. The two weights sum to one.
- $K_{\text{bf}}$ is the wave travel time at bankfull depth (s).
- $K_{\text{shallow}}$ is the wave travel time at one-tenth of bankfull depth (s).

At either reference depth, the travel time is the time a disturbance needs to move the length of the reach.

$$
K_d = \frac{1000 L}{c_k} \qquad \text{7:1.4.10}
$$

where:

- $K_d$ is the storage time constant at the reference depth (s).
- $L$ is reach length (km).
- $c_k$ is wave celerity at that depth (m/s).

Celerity is the change in discharge per unit change in flow cross section. It describes the speed of a flow disturbance. The routing approximation takes celerity to be five-thirds of the mean water velocity. This factor follows from Manning flow in a wide rectangular channel with constant slope and roughness, for which hydraulic radius is approximately proportional to flow area.

$$
c_k \approx \frac{5}{3} v \qquad \text{7:1.4.12}
$$

where:

- $c_k$ is wave celerity (m/s).
- $v$ is mean water velocity at the reference depth (m/s).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Prism and wedge storage | 7:1.4.1 | Used only to derive the coefficients; storage is not calculated from it. |
| Volume recurrence | 7:1.4.7 | Direct, then bounded between zero and the available storage. |
| Routing weights | 7:1.4.4–7:1.4.6 | Direct, with a clamp of the current-inflow weight at zero and renormalization to a sum of one. |
| Interval condition | 7:1.4.8 | Upper limit used to subdivide the interval at initialization. Lower limit handled by the clamp. |
| Storage time constant | 7:1.4.9, 7:1.4.10, 7:1.4.12 | Direct, at one-tenth and full bankfull depth. |

#### Initialization

**Storage time constants — direct.** [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L150-L166) estimates velocity at 0.1 and 1.0 times bankfull depth and converts it to hours with reach length in kilometers. Dividing seconds by 3,600 in equation 7:1.4.10 gives the same conversion.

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

[qman.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L14-L21) uses the rounded exponent 0.6666 and divides by n + 0.001. See known implementation issues below for the channel geometry used here.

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

For valid storage times and wedge weights, subdivision meets the upper interval limit and the clamp handles the lower limit.

The seed values for the previous inflow and outflow volumes are set at [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L187-L191).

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

**Inflow and daily execution.** [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L169-L170) calls the shared router, and [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L90-L124) loops over `nsteps`, advancing the base inflow index after each group of `substeps`. Line 119 overwrites the earlier inflow assignment, including the fallback to the daily hydrograph, and the value is assigned only when the incoming hydrograph exceeds 1.e-6 m³.

For a daily time step the router forces both counts to one ([ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L91-L94)).

**Channel inputs.** [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L73-L101) copies channel geometry and applies slope and roughness fallbacks. If the calculated bottom width is nonpositive, [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L41) sets it to half the bankfull top width and updates the side-slope ratio before travel times are computed.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $V_{\text{stored}}$, $q_{\text{in}}$, $q_{\text{out}}$ | No code value | Derivation only |
| $V_{\text{out},2}$ | `outflo` | Calculated result (m³) |
| $V_{\text{in},2}$ | `inflo` | Step inflow (m³) |
| $V_{\text{in},1}$, $V_{\text{out},1}$ | `in1_vol`, `out1_vol` | Saved from the previous step (m³) |
| $C_1$, $C_2$, $C_3$ | `sd_ch(i)%msk%c1`, `c2`, `c3` | Calculated at initialization |
| $\Delta t$ | `det` | Model time step divided by substeps (h) |
| $X$ | `bsn_prm%msk_x` | [msk_x](../../../introduction-1/basin-1/parameters.bsn/msk_x.md) in `parameters.bsn` |
| $K$ | `xkm` | Calculated result (h) |
| $w_{\text{bf}}$ | `msk1` | [msk_co1](../../../introduction-1/basin-1/parameters.bsn/msk_co1.md), normalized with `msk_co2` |
| $w_{\text{shallow}}$ | `msk2` | [msk_co2](../../../introduction-1/basin-1/parameters.bsn/msk_co2.md), normalized with `msk_co1` |
| $K_{\text{bf}}$, $K_{\text{shallow}}$, $K_d$ | `stor_dis_bf`, `stor_dis_01bf` | Calculated (h) |
| $L$ | `sd_ch(i)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| $c_k$, $v$ | `celerity`, `vel` | Calculated results (m/s) |

The [rte_cha](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) setting in `codes.bsn` selects this method when it is `1`. Velocity comes from the reach [slope](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md), [roughness](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md), [width](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [depth](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md), and [side slope](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md) in `hyd-sed-lte.cha`.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (5)</summary>

* **Channel geometry:** [`sd_hydsed_init.f90#L154-L162`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L154-L162) omits a factor of depth in the side term of the area and uses both the side-slope ratio and its reciprocal, which affects the hydraulic radius and travel times (from source reading).
* **Initial inflow and outflow volumes:** [`sd_hydsed_init.f90#L187-L191`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L187-L191) divides a rate by seconds per step, which does not give a volume, and uses the rating before the channel's initial depth is set (from source reading).
* **Daily runs undo the subdivision:** [`ch_rtmusk.f90#L91-L94`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L91-L94) forces one step for daily runs without recalculating the coefficients, so they belong to the shorter interval; the daily inflow is also assigned to the step array only when the stored count is already one ([`sd_channel_control3.f90#L113-L115`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L113-L115)) (from source reading).
* **Stale inflow:** [`ch_rtmusk.f90#L90-L124`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L90-L124) can reuse the previous inflow when the channel holds water and there is no new inflow (from source reading).
* **Calibrating the weights has no effect:** The time constant and weights are calculated before calibration changes are applied ([`main.f90.in#L72-L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L72-L121)), so calibrating `msk_co1`, `msk_co2`, or `msk_x` does not change routing (from source reading).

</details>

### Changes from SWAT 2009

- The prism and wedge model, the three-term recurrence, and the weighted wave travel time are retained.
- The routed outflow is limited to the water available in the reach.
- The two time-constant weights are normalized to sum to one.
- The weight on current inflow is not allowed to be negative.

### Related literature

- Chow, V. T., D. R. Maidment, and L. W. Mays. (1988). *Applied Hydrology*. McGraw-Hill.
- Cunge, J. A. (1969). On the subject of a flood propagation computation method (Muskingum method). *Journal of Hydraulic Research* 7(2):205–230. [DOI](https://doi.org/10.1080/00221686909500264)
- Kim, N. W., and J. Lee. (2009). Enhancement of the channel routing module in SWAT. *Hydrological Processes* 24(1):96–107. [DOI](https://doi.org/10.1002/hyp.7474)
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:1.4, equations 7:1.4.1–7:1.4.12, pp. 435–437. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=463)
- Overton, D. E. (1966). Muskingum flood routing of upland streamflow. *Journal of Hydrology* 4:185–200.
