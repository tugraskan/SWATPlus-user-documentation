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

This rule is a simplification and does not follow exactly from equation 7:1.3.7. Keeping the storage term in the continuity balance, with beginning storage equal to travel time times beginning outflow, gives an ending rate of $SC\,(q_{\text{in,mean}} + V_{\text{stored},1}/\Delta t - q_{\text{out},1}/2)$. The volume rule omits the last term, so for the same beginning state it releases more water whenever there is beginning outflow.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 7:1.3.1 Continuity | Direct. Each routing step removes the released volume from the combined channel and floodplain storage. |
| 7:1.3.4–7:1.3.8 Travel-time storage coefficient | Transformed. The code uses the travel time of the previous outflow from the rating curve, multiplies the result by a basin factor and caps it at one. A two-travel-time version on the line above is overwritten. |
| 7:1.3.11 Release volume | Direct, applied to the combined storage after the step's inflow is added. |

[sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L169-L170) calls the shared router for every channel. In [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L139-L156), `bsn_cc%rte == 1` selects Muskingum, and every other value runs the variable-storage branch; the documented choice is `rte_cha = 0`. The older [ch_rtday.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtday.f90#L197-L211) also contains a variable-storage calculation, but nothing calls it in this version.

**Storage coefficient — transformed.** [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L152-L155) first sets `scoef` from the mean of the incoming and previous outflow travel times, then overwrites it. Only the second assignment is active:

$$
SC_{\text{applied}} = \min\!\left(1,\, f \frac{2\Delta t}{2TT_{\text{prev}} + \Delta t}\right)
$$

where $SC_{\text{applied}}$ is the dimensionless release fraction, $f$ is the dimensionless basin multiplier, $\Delta t$ is the routing interval ($\text{h}$), and $TT_{\text{prev}}$ is the travel time of the previous outflow from the rating curve ($\text{h}$).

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

**Travel time and constants.** Travel times come from the rating curve built in [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L219-L228) and [qman.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L14-L21); see [Flow Rate and Velocity](flow-rate-and-velocity.md) and [Channel Characteristics](channel-characteristics.md). [basin_read_prm.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_read_prm.f90#L15-L27) reads the basin multiplier, which [basin_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_module.f90#L108-L111) initializes to 1.0.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Release fraction $SC$ | `scoef` | Calculated each step; limited to 1 |
| Basin multiplier $f$ | `bsn_prm%scoef` | [scoef](../../../introduction-1/basin-1/parameters.bsn/scoef.md) |
| Routing interval $\Delta t$ | `dthr` (h), `dts` (s) | Model time step divided by substeps; 1 substep for daily runs |
| Previous-outflow travel time $TT_{\text{prev}}$ | `ch_rcurv(jrch)%out1%ttime` | Rating curve at the previous outflow rate (h) |
| Available water $V_{\text{in}} + V_{\text{stored},1}$ | `tot_stor(jrch)%flo` | Channel plus floodplain storage after inflow is added (m³) |
| Release volume $V_{\text{out},2}$ | `outflo` | Calculated result (m³) |
| Routing method | `bsn_cc%rte` | [rte_cha](../../../introduction-1/basin-1/codes.bsn/rte_cha.md); `0` selects variable storage |
| Reach length | `sd_ch(i)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| Slope | `sd_ch(i)%chs` | [slp](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md); values below 1.e-9 become 1.e-6 |
| Roughness | `sd_ch(i)%chn` | [mann](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md); values below 0.01 become 0.01 |
| Bankfull width and depth | `sd_ch(i)%chw`, `sd_ch(i)%chd` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) |
| Side slope | `sd_ch(i)%chss` | [side_slp](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md); a nonpositive bottom width resets it ([sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L41)) |
| Constants | `2.`, `1.`, `1.e-6` | Built into the code |

The rating-curve geometry mixes side-slope conventions and omits a depth factor in the main-channel area term, which affects the travel times used here (see [Channel Characteristics](channel-characteristics.md)).

### Changes from SWAT 2009

SWAT+ retains the release-fraction rule in equation 7:1.3.11. The SWAT 2009 derivation uses one representative travel time for the interval. The shared SWAT+ router carries forward travel time from the previous outflow rating and adds a basin multiplier. This makes the active release fraction depend on the previous routed discharge and the current interval length. [SWAT 2009 theoretical documentation, pp. 433–434](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=461)

### Related literature

- Williams, J. R. (1969). *Flood routing with variable travel time or variable storage coefficients*. Introduces the variable-storage routing method. [Transactions of the ASAE](https://doi.org/10.13031/2013.38772)
- Williams, J. R., and R. W. Hann (1972). *HYMO, a problem-oriented computer language for building hydrologic models*. Describes the HYMO model that used this routing approach. [Water Resources Research](https://doi.org/10.1029/WR008i001p00079)
- Arnold, J. G., J. R. Williams, and D. R. Maidment (1995). *Continuous-time water and sediment-routing model for large basins*. Describes its use in the ROTO model.
- Kim, N. W., and J. Lee (2009). *Enhancement of the channel routing module in SWAT*. Presents the SWAT storage-coefficient and Muskingum equations and proposes changes to channel routing. [Hydrological Processes](https://doi.org/10.1002/hyp.7474)
- Nguyen, V. T., J. Dietrich, B. Uniyal, and D. A. Tran (2018). *Verification and correction of the hydrologic routing in the Soil and Water Assessment Tool*. Re-examines the derivation and code of SWAT routing in an earlier model version. [Water](https://doi.org/10.3390/w10101419)
