# Variable Storage Routing Method

When water enters a reach faster than it leaves, the reach stores part of the flood wave. When inflow falls, stored water can sustain outflow. Variable storage routing estimates the fraction of available water released in each interval from the travel time through the reach. A shorter travel time relative to the routing interval releases a larger fraction.

For a reach with no other water exchanges during the routing interval, the change in storage follows from conservation of water.

$$
V_{\text{in}} - V_{\text{out}} = \Delta V_{\text{stored}} \qquad \text{7:1.3.1}
$$

where:

- $V_{\text{in}}$ is the inflow volume over the interval (m³).
- $V_{\text{out}}$ is the outflow volume over the interval (m³).
- $\Delta V_{\text{stored}}$ is the end-of-interval storage minus the beginning storage (m³).

Travel time is the ratio of stored water to discharge. SWAT+ takes it from the reach [rating curve](flow-rate-and-velocity.md). Treating travel time as constant within the interval, the classical derivation writes the ending outflow rate as a weighted mix of the mean inflow rate and the beginning outflow rate. The weight on mean inflow is the storage coefficient, which depends on the interval length relative to travel time.

$$
SC = \frac{2 \Delta t}{2 TT + \Delta t} \qquad \text{7:1.3.2}
$$

where:

- $SC$ is the dimensionless storage coefficient.
- $\Delta t$ is the routing interval (s).
- $TT$ is the representative reach travel time (s).

The coefficient reaches one when the travel time is half the interval or less, so a short reach routed with a daily step releases all its water each day. SWAT+ also scales the coefficient by a basin multiplier.

In the volume-routing rule, the same coefficient form determines the fraction released from beginning storage plus the interval's inflow. The release fraction is capped at one so the reach can release at most the available water.

$$
V_{\text{out},2} = SC \left(V_{\text{in}} + V_{\text{stored},1}\right) \qquad \text{7:1.3.3}
$$

where:

- $V_{\text{out},2}$ is the outflow volume assigned to the interval (m³).
- $SC$ is the release fraction, no larger than one.
- $V_{\text{in}}$ is the interval inflow volume (m³).
- $V_{\text{stored},1}$ is beginning reach storage (m³).

This rule is a simplification of the derivation above. Keeping the storage term in the continuity balance, with beginning storage equal to travel time times beginning outflow, gives an ending rate of $SC\,(q_{\text{in,mean}} + V_{\text{stored},1}/\Delta t - q_{\text{out},1}/2)$, where $q_{\text{in,mean}}$ is the mean inflow rate and $q_{\text{out},1}$ the beginning outflow rate. The volume rule omits the last term, so for the same beginning state it releases more water whenever there is beginning outflow.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Continuity | 7:1.3.1 | Direct. Each routing step removes the released volume from the combined channel and floodplain storage. |
| Storage coefficient | 7:1.3.2 | Transformed. The code uses the travel time of the previous outflow, multiplies by a basin factor, and caps the result at one. |
| Release volume | 7:1.3.3 | Direct, applied to the combined storage after the step's inflow is added. |

[sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L169-L170) calls the shared router for every channel. In [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L139-L156), `bsn_cc%rte == 1` selects Muskingum, and every other value runs the variable-storage branch; the documented choice is `rte_cha = 0`. The older [ch_rtday.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtday.f90#L197-L211) also contains a variable-storage calculation, but nothing calls it in this version.

**Storage coefficient — transformed.** [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L152-L155) first sets `scoef` from the mean of the incoming and previous outflow travel times, then overwrites it. Only the second assignment is active:

$$
SC_{\text{applied}} = \min\!\left(1,\, f \frac{2\Delta t}{2TT_{\text{prev}} + \Delta t}\right)
$$

where:

- $SC_{\text{applied}}$ is the dimensionless release fraction.
- $f$ is the dimensionless basin multiplier.
- $\Delta t$ is the routing interval (h).
- $TT_{\text{prev}}$ is the travel time of the previous outflow from the rating curve (h).

```fortran
            scoef = dthr / (ch_rcurv(jrch)%in2%ttime + ch_rcurv(jrch)%out1%ttime + dthr)
            scoef = bsn_prm%scoef * 2. * dthr / (2.* ch_rcurv(jrch)%out1%ttime + dthr)
            scoef = Min (scoef, 1.)
            outflo = scoef * tot_stor(jrch)%flo
```

**Release and storage update — direct.** The release volume is converted to a rate for the next rating-curve lookup, then removed from the combined storage in [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L159-L169):

```fortran
          outflo_rate = outflo / dts      !convert to cms
          call rcurv_interp_flo (jrch, outflo_rate)
          ch_rcurv(jrch)%out2 = rcurv

          !! add outflow to daily hydrograph and subdaily flow
          rto = outflo / tot_stor(jrch)%flo
          rto = Min (1., rto)
          ht2 = ht2 + rto * tot_stor(jrch)
          ob(icmd)%hyd_flo(1,irtstep) = ob(icmd)%hyd_flo(1,irtstep) + outflo
          !! subtract outflow from total storage
          tot_stor(jrch) = (1. - rto) * tot_stor(jrch)
```

The remaining water is then split at the bankfull channel volume ([ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L176-L186)), and storage below 1.e-6 m³ bypasses routing ([ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L133-L137)).

**Routing interval — direct.** The interval comes from the model time step and the number of substeps ([ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L97-L98)). For a daily time step, [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L91-L94) and [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L182-L185) set the number of substeps to one, so no subdivision applies:

```fortran
      if (bsn_cc%rte == 0 .and. time%step <= 1) then
        sd_ch(i)%msk%substeps = 1
      end if
      sd_ch(i)%msk%nsteps = time%step * sd_ch(i)%msk%substeps
```

**Inflow.** Both routing methods take the step inflow from the stored subdaily inflow array divided by the substeps ([ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L109-L124)); line 119 overwrites the daily-volume fallback assigned on lines 111–116. [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L113-L115) sets the first inflow slot from the daily hydrograph when the step count is one. Inflow is added to storage as a fraction of the incoming hydrograph, bounded between zero and one.

**Travel time and constants.** Travel times come from the rating curve built in [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L145-L146) and [qman.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L14-L21); see [Flow Rate and Velocity](flow-rate-and-velocity.md) and [Channel Characteristics](channel-characteristics.md). [basin_read_prm.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_read_prm.f90#L15-L27) reads the basin multiplier, which [basin_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_module.f90#L108-L111) initializes to 1.0.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $V_{\text{in}}$ | `inflo`, `rto * ht1` | Step inflow |
| $V_{\text{out}}$, $V_{\text{out},2}$ | `outflo` | Calculated result (m³) |
| $\Delta V_{\text{stored}}$ | Change in `tot_stor(jrch)%flo` | Calculated result |
| $V_{\text{in}} + V_{\text{stored},1}$ | `tot_stor(jrch)%flo` | Channel plus floodplain storage after inflow is added (m³) |
| $SC$, $SC_{\text{applied}}$ | `scoef` | Calculated each step |
| $f$ | `bsn_prm%scoef` | [scoef](../../../introduction-1/basin-1/parameters.bsn/scoef.md) in `parameters.bsn` |
| $\Delta t$ | `dthr` (h), `dts` (s) | Model time step divided by substeps; 1 substep for daily runs |
| $TT$, $TT_{\text{prev}}$ | `ch_rcurv(jrch)%out1%ttime` | Rating curve at the previous outflow rate (h) |

The [rte_cha](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) setting in `codes.bsn` selects this method when it is `0`. The rating curve, and so the travel time, is built from the reach [length](../../../introduction-1/channels/hyd-sed-lte.cha/len.md), [slope](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md), [roughness](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md), [width](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [depth](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md), and [side slope](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md) in `hyd-sed-lte.cha`.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Everything is released after an empty reach:** [`ch_rtmusk.f90#L132-L137`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L132-L137) zeroes the stored previous rating, including its travel time, so on the next wet step the coefficient is the smaller of 1 and twice the basin multiplier; with the default multiplier all water leaves at once (from source reading).
* **Channel geometry:** The travel times come from a rating curve whose geometry mixes side-slope conventions and omits a depth factor in the area (see [Channel Characteristics](channel-characteristics.md)) (from source reading).

</details>

### Changes from SWAT 2009

- The release rule (SWAT 2009 equation 7:1.3.11) is retained.
- Travel time comes from the rating curve at the previous outflow, not from the storage and outflow of the current interval.
- A basin multiplier scales the storage coefficient.

### Related literature

- Arnold, J. G., J. R. Williams, and D. R. Maidment. (1995). Continuous-time water and sediment-routing model for large basins. *Journal of Hydraulic Engineering* 121(2):171–183.
- Kim, N. W., and J. Lee. (2009). Enhancement of the channel routing module in SWAT. *Hydrological Processes* 24(1):96–107. [DOI](https://doi.org/10.1002/hyp.7474)
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:1.3, equations 7:1.3.1–7:1.3.11, pp. 433–434. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=461)
- Nguyen, V. T., J. Dietrich, B. Uniyal, and D. A. Tran. (2018). Verification and correction of the hydrologic routing in the Soil and Water Assessment Tool. *Water* 10(10):1419. [DOI](https://doi.org/10.3390/w10101419)
- Williams, J. R. (1969). Flood routing with variable travel time or variable storage coefficients. *Transactions of the ASAE* 12(1):100–103.
- Williams, J. R., and R. W. Hann. (1972). HYMO, a problem-oriented computer language for building hydrologic models. *Water Resources Research* 8(1):79–86. [DOI](https://doi.org/10.1029/WR008i001p00079)
