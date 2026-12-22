# Variable Storage Routing Method

When water enters a reach faster than it leaves, the reach stores part of the flood wave. When inflow falls, stored water can sustain outflow. Variable storage routing estimates the fraction of available water released in each interval from the travel time through the reach. A shorter travel time relative to the routing interval releases a larger fraction.

For a reach with no other water exchanges during the routing interval, the change in storage follows from conservation of water.

$$
V_{\text{in}} - V_{\text{out}} = \Delta V_{\text{stored}} \qquad \text{7:1.3.1}
$$

where:

- $V_{\text{in}}$ and $V_{\text{out}}$ are the inflow and outflow volumes over the interval ($\text{m}^3$).
- $\Delta V_{\text{stored}}$ is the end-of-interval storage minus the beginning storage ($\text{m}^3$).

The release fraction depends on the length of the interval relative to the travel time. A basin multiplier adjusts the result, and the reach cannot release more than the available water.

$$
SC = \min\!\left(1,\ f\,\frac{2\Delta t}{2TT + \Delta t}\right) \qquad \text{7:1.3.2}
$$

where:

- $SC$ is the dimensionless storage coefficient.
- $f$ is the dimensionless basin multiplier.
- $\Delta t$ is the routing interval (h).
- $TT$ is the reach travel time at the previous outflow rate (h).

The coefficient determines the outflow from the water that was stored at the beginning of the interval and the water that entered during it.

$$
V_{\text{out}} = SC \left(V_{\text{in}} + V_{\text{stored},1}\right) \qquad \text{7:1.3.3}
$$

where:

- $V_{\text{in}}$ and $V_{\text{out}}$ are the inflow and outflow volumes over the interval ($\text{m}^3$).
- $SC$ is the dimensionless storage coefficient.
- $V_{\text{stored},1}$ is the reach storage at the beginning of the interval ($\text{m}^3$).

The coefficient has the same form as in the classical derivation, which applies it to flow rates and averages the outflow over the interval. Applying it to volumes is a simplification. For the same beginning state, it releases more water whenever there was outflow at the start of the interval.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:1.3.1 Continuity | $V_{\text{in}} - V_{\text{out}} = \Delta V_{\text{stored}}$ | **Direct**. Each routing step removes the released volume from the combined channel and floodplain storage. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L159-L169) |
| 7:1.3.2 Storage coefficient | $SC = \min\!\left(1,\ f\,\frac{2\Delta t}{2TT + \Delta t}\right)$ | **Modified**. Uses the travel time of the previous outflow from the rating curve. An earlier line with two travel times is overwritten. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L152-L155) |
| 7:1.3.3 Release volume | $V_{\text{out}} = SC \left(V_{\text{in}} + V_{\text{stored},1}\right)$ | **Direct**. Applied to the combined storage after the inflow of the step is added. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L156-L169) |

[sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L169-L170) calls the shared router for every channel. In [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L139-L156), `bsn_cc%rte == 1` selects Muskingum, and every other value runs the variable-storage branch; the documented choice is `rte_cha = 0`. The older [ch_rtday.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtday.f90#L197-L211) also contains a variable-storage calculation, but nothing calls it in this version.

**Storage coefficient — modified.** [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L152-L155) first sets `scoef` from the mean of the incoming and previous outflow travel times, then overwrites it. Only the second assignment is active:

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

Inputs and state used on this page:

- Routing method: `bsn_cc%rte`. [rte_cha](../../../introduction-1/basin-1/codes.bsn/rte_cha.md); `0` selects variable storage
- Reach length: `sd_ch(i)%chl`. [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km)
- Slope: `sd_ch(i)%chs`. [slp](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md); values below 1.e-9 become 1.e-6
- Roughness: `sd_ch(i)%chn`. [mann](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md); values below 0.01 become 0.01
- Bankfull width and depth: `sd_ch(i)%chw`, `sd_ch(i)%chd`. [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md)
- Side slope: `sd_ch(i)%chss`. [side_slp](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md); a nonpositive bottom width resets it ([sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L41))

The rating-curve geometry mixes side-slope conventions and omits a depth factor in the main-channel area term, which affects the travel times used here (see [Channel Characteristics](channel-characteristics.md)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Release fraction $SC$ | `scoef` | Calculated each step; limited to 1 |
| Basin multiplier $f$ | `bsn_prm%scoef` | [scoef](../../../introduction-1/basin-1/parameters.bsn/scoef.md) |
| Routing interval $\Delta t$ | `dthr` (h), `dts` (s) | Model time step divided by substeps; 1 substep for daily runs |
| Previous-outflow travel time $TT$ | `ch_rcurv(jrch)%out1%ttime` | Rating curve at the previous outflow rate (h) |
| Available water $V_{\text{in}} + V_{\text{stored},1}$ | `tot_stor(jrch)%flo` | Channel plus floodplain storage after inflow is added (m³) |
| Release volume $V_{\text{out}}$ | `outflo` | Calculated result (m³) |
| Storage change $\Delta V_{\text{stored}}$ ($\text{m}^3$) | Change in `tot_stor(jrch)%flo` | Channel plus floodplain storage |
| Inflow $V_{\text{in}}$ and beginning storage $V_{\text{stored},1}$ ($\text{m}^3$) | `inflo`, `tot_stor(jrch)%flo` before inflow | Combined before the release is calculated |

### Changes from SWAT 2009

SWAT+ retains the release rule of SWAT 2009 (equation 7:1.3.11). The SWAT 2009 derivation uses one representative travel time for the interval. The shared SWAT+ router carries forward travel time from the previous outflow rating and adds a basin multiplier. This makes the active release fraction depend on the previous routed discharge and the current interval length.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:1.3, Eq. 7:1.3.1–7:1.3.11 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Williams, J.R. 1969. Flood routing with variable travel time or variable storage coefficients. Trans. ASAE 12(1):100-103.
- Williams, J.R. and R.W. Hann. 1972. HYMO, a problem-oriented computer language for building hydrologic models. Water Resour. Res. 8(1):79-86. [DOI](https://doi.org/10.1029/WR008i001p00079).
- Arnold, J.G., J.R. Williams and D.R. Maidment. 1995. Continuous-time water and sediment-routing model for large basins. Journal of Hydraulic Engineering 121(2):171-183.
- Kim, N.W. and J. Lee. 2009. Enhancement of the channel routing module in SWAT. _Hydrological Processes_ 24(1):96-107 (published online 2009). [DOI](https://doi.org/10.1002/hyp.7474).
- Nguyen, V.T., J. Dietrich, B. Uniyal, and D.A. Tran. 2018. Verification and correction of the hydrologic routing in the Soil and Water Assessment Tool. _Water_ 10(10):1419. [DOI](https://doi.org/10.3390/w10101419).
