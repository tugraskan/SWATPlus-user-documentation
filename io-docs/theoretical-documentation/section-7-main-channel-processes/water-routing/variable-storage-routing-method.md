# Variable Storage Routing Method

When water enters a reach faster than it leaves, the reach stores part of the flood wave. When inflow falls, stored water can sustain outflow. Variable storage routing estimates the fraction of available water released in each interval from the travel time through the reach. A shorter travel time relative to the routing interval releases a larger fraction.

For a reach with no other water exchanges during the routing interval, the change in storage follows from conservation of water.

$$
V_{\text{in}} - V_{\text{out}} = \Delta V_{\text{stored}} \qquad \text{7:1.3.1}
$$

where $V_{\text{in}}$ and $V_{\text{out}}$ are the inflow and outflow volumes over the interval ($\text{m}^3$), and $\Delta V_{\text{stored}}$ is the end-of-interval storage minus the beginning storage ($\text{m}^3$).

For positive discharge, the ratio of storage to discharge gives a representative travel time.

$$
TT = \frac{V_{\text{stored}}}{q_{\text{out}}} \qquad \text{7:1.3.4}
$$

where $TT$ is travel time ($\text{s}$), $V_{\text{stored}}$ is reach storage ($\text{m}^3$), and $q_{\text{out}}$ is the corresponding outflow rate ($\text{m}^3/\text{s}$).

Treating travel time as constant within the interval, the classical storage-coefficient derivation uses the mean of the endpoint outflow rates in the continuity balance. Substituting storage as travel time times outflow gives a weighted update for the endpoint discharge.

$$
q_{\text{out},2} = SC\,q_{\text{in,mean}} + (1-SC)\,q_{\text{out},1} \qquad \text{7:1.3.7}
$$

where $q_{\text{out},2}$ and $q_{\text{out},1}$ are the ending and beginning outflow rates ($\text{m}^3/\text{s}$), $q_{\text{in,mean}}$ is the mean inflow rate over the interval ($\text{m}^3/\text{s}$), and $SC$ is the dimensionless weight on mean inflow.

The weight depends on the interval length relative to travel time.

$$
SC = \frac{2 \Delta t}{2 TT + \Delta t} \qquad \text{7:1.3.8}
$$

where $SC$ is the dimensionless storage coefficient, $\Delta t$ is the routing interval ($\text{s}$), and $TT$ is the representative reach travel time ($\text{s}$).

In the volume-routing rule, the same coefficient form determines the fraction released from beginning storage plus the interval's inflow. The release fraction is capped at one so the reach can release at most the available water.

$$
V_{\text{out},2} = SC \left(V_{\text{in}} + V_{\text{stored},1}\right) \qquad \text{7:1.3.11}
$$

where $V_{\text{out},2}$ is the outflow volume assigned to the interval ($\text{m}^3$), $SC$ is the capped dimensionless release fraction, $V_{\text{in}}$ is the interval inflow volume ($\text{m}^3$), and $V_{\text{stored},1}$ is beginning reach storage ($\text{m}^3$).

### Source Code Implementation

[`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L166-L170) calls the shared routing routine. In [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L133-L156), `bsn_cc%rte == 1` selects Muskingum and the other branch implements Variable Storage, the documented choice for `rte_cha = 0`. The older [`ch_rtday.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtday.f90#L197-L211) contains a variable-storage calculation and has no callers at this revision.

For daily Variable Storage, [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L173-L185) forces `substeps = 1` when `bsn_cc%rte == 0 .and. time%step <= 1`. At runtime [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L90-L107) also sets both routing counts to one for `time%step == 1`. The interval `dthr` comes from `time%dtm / substeps / 60.` in hours. [`proc_bsn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_bsn.f90#L25-L29) sets the base interval to 1,440 minutes divided by the number of model steps per day.

Both methods take the current inflow from `ob(icmd)%tsin(irtstep) / substeps`. In [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L109-L130), line 119 overwrites the assignment from lines 111–116, including the daily-volume fallback. [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L109-L128) seeds the first inflow slot from `ht1%flo` when the routing step count is already one before the call. Inflow is added to combined channel and floodplain storage as a fraction of `ht1`, bounded between zero and one.

In [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L149-L156), line 153 overwrites the two-travel-time coefficient on line 152. The applied coefficient uses the previous outflow travel time only. It scales equation 7:1.3.8 by the basin multiplier and imposes an upper cap of one.

$$
SC_{\text{applied}} = \min\!\left(1,\, f \frac{2\Delta t}{2TT_{\text{prev}} + \Delta t}\right)
$$

where $SC_{\text{applied}}$ is the dimensionless release fraction, $f$ is the dimensionless basin multiplier, $\Delta t$ is the routing interval ($\text{h}$), and $TT_{\text{prev}}$ is the previous outflow rating-curve travel time ($\text{h}$).

```fortran
            scoef = dthr / (ch_rcurv(jrch)%in2%ttime + ch_rcurv(jrch)%out1%ttime + dthr)
            scoef = bsn_prm%scoef * 2. * dthr / (2.* ch_rcurv(jrch)%out1%ttime + dthr)
            scoef = Min (scoef, 1.)
            outflo = scoef * tot_stor(jrch)%flo
```

The combined volume `tot_stor(jrch)%flo` supplies the available water in equation 7:1.3.11. [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L158-L188) converts the release volume to a rate with `outflo / dts`, looks up the next outflow travel time, deducts release and partitions the remaining water at the bankfull volume. Storage below `1.e-6` m³ bypasses routing. [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L219-L228) initializes the outflow rating from the starting depth. The curve uses mean water velocity to compute travel time. [`qman.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L14-L21) uses the rounded hydraulic-radius exponent `0.6666` and divides by `n + 0.001`. The routine [`rcurv_interp_flo.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rcurv_interp_flo.f90#L15-L36) looks it up by discharge.

[`basin_read_prm.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_read_prm.f90#L15-L27) reads the basin multiplier, initialized to `1.0` in [`basin_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_module.f90#L108-L111). Channel inputs are copied and adjusted in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L73-L101). [`sd_rating_curve.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L55) resets a nonpositive bottom width to half the bankfull width and recalculates the side slope. The pinned code uses inconsistent side-slope conventions and omits a depth factor in the main-channel area term, which affects the rating-curve travel times.

| Input | How SWAT+ uses it |
| --- | --- |
| [`rte_cha`](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) | Selects Variable Storage with `0`. |
| [`scoef`](../../../introduction-1/basin-1/parameters.bsn/scoef.md) | Multiplies the active storage coefficient before the upper cap. |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length in kilometres. |
| [`slp`](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md) | Longitudinal slope used in Manning velocity. Values below `1.e-9` are replaced with `1.e-6`. |
| [`mann`](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md) | Manning roughness for the main channel. Values below `0.01` are raised to `0.01`. |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Top width at bankfull depth, used to derive bottom width. |
| [`dp`](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) | Bankfull depth, which sets the reference depths for the geometry. |
| [`side_slp`](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md) | Channel side-slope ratio used in section geometry, subject to the bottom-width fallback described above. |

### Changes from SWAT 2009

SWAT+ retains the release-fraction rule in equation 7:1.3.11. The SWAT 2009 derivation uses one representative travel time for the interval. The shared SWAT+ router carries forward travel time from the previous outflow rating and adds a basin multiplier. This makes the active release fraction depend on the previous routed discharge and the current interval length. [SWAT 2009 theoretical documentation, pp. 433–434](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=461)

### Related literature

- Williams, J. R. (1969). *Flood routing with variable travel time or variable storage coefficients*. Introduces the variable-storage routing method. [Transactions of the ASAE](https://doi.org/10.13031/2013.38772)
- Williams, J. R., and R. W. Hann (1973). *HYMO, a problem-oriented computer language for building hydrologic models*. Describes the HYMO model that used this routing approach.
- Arnold, J. G., J. R. Williams, and D. R. Maidment (1995). *Continuous-time water and sediment-routing model for large basins*. Describes its use in the ROTO model.
