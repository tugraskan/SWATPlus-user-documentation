# Evaporation Losses

Evaporation transfers water from the stream surface to the atmosphere. Daily potential evapotranspiration describes atmospheric demand as an equivalent water depth. An empirical reach coefficient scales that depth for the open-water surface. The calculation represents the exposed surface as reach length times bankfull top width, so the same area is used at shallow and bankfull stages.

$$
V_{\text{pot}} = \eta_{\text{ch}} E_0 L W_{\text{bf}} \qquad \text{7:1.6.1}
$$

where:

- $V_{\text{pot}}$ is the potential evaporation volume over one day (m³).
- $\eta_{\text{ch}}$ is the dimensionless reach evaporation coefficient.
- $E_0$ is the potential evapotranspiration depth accumulated over that day (mm).
- $L$ is the reach length (km).
- $W_{\text{bf}}$ is the bankfull top width (m).

Converting the reach length to meters and the evaporation depth to meters introduces reciprocal factors of 1,000. The coefficient is a calibration factor, conventionally between 0 and 1.

The loss cannot exceed the water left in the main channel after outflow routing and [transmission loss](transmission-losses.md). Water held on the floodplain inside the reach does not evaporate.

Channel evaporation, like [reservoir evaporation](../../section-8-water-bodies/impoundment-water-routing/reservoirs/evaporation.md), removes pure water and leaves suspended sediment and dissolved solute mass in storage during the evaporation step. If water remains, the same dissolved mass occupies a smaller volume and its concentration rises.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Potential evaporation | 7:1.6.1 | Changed from SWAT 2009 equation 7:1.6.1. Uses the full day and bankfull width instead of the flowing fraction and water-level width. |

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L211-L224) applies evaporation after transmission loss, only when main-channel storage exceeds 1.e-6 m³. A stage-dependent surface-area branch is commented out ([lines 213–215](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L213-L215)), so the area is always the bankfull rectangle. The code stores it in `topw` as square meters.

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L211-L225)

```fortran
      if (ch_stor(jrch)%flo > 1.e-6) then
        !! calculate width of channel at water level - flood plain evap calculated in wetlands
        !if (dep_flo <= sd_ch(jrch)%chd) then
        !  topw = ch_rcurv(jrch)%out2%surf_area
        !else
          topw = 1000. * sd_ch(jrch)%chl * sd_ch(jrch)%chw
        !end if
        iwst = ob(icmd)%wst
        !! mm/day * m2 / 1000.
        evap = bsn_prm%evrch * wst(iwst)%weat%pet * topw / 1000.
        evap = Min(evap, ch_stor(jrch)%flo)
        rto = evap / ch_stor(jrch)%flo
        ch_stor(jrch)%flo = (1. - rto) * ch_stor(jrch)%flo
      end if
      ch_wat_d(ich)%evap = evap
```

The evaporation depth comes from the weather station assigned to the channel. The value read here is a [Hargreaves estimate](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L199-L210) that is recalculated for every station each day, replacing any measured value, and is at least 0.01 mm. The potential evapotranspiration method selected for HRUs therefore does not change this calculation. The loss reduces only the water in storage; sediment and dissolved mass are untouched.

The coefficient is `evrch` in `parameters.bsn`. A value below 1.e-6 is [reset to 0.60](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L32), so entering zero does not turn channel evaporation off.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\eta_{\text{ch}}$ | `bsn_prm%evrch` | [evap_adj](../../../introduction-1/basin-1/parameters.bsn/evap_adj.md) in `parameters.bsn` |
| $E_0$ | `wst(iwst)%weat%pet` | Daily Hargreaves estimate for the weather station (mm) |
| $L$ | `sd_ch(jrch)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) in `hyd-sed-lte.cha` (km) |
| $W_{\text{bf}}$ | `sd_ch(jrch)%chw` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) (m) |
| $V_{\text{pot}}$ | `evap` before the cap | Calculated (m³); the capped value is reported as `ch_wat_d(ich)%evap` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **No loss after a full release:** [`ch_rtmusk.f90#L211-L224`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L211-L224) applies evaporation only to water left in the channel after routing, so a reach that releases all its water in the step loses none (from source reading).

</details>

### Changes from SWAT 2009

- Evaporation uses the fixed bankfull top width. SWAT 2009 used the width at the water level.
- The daily demand is applied in full. SWAT 2009 scaled it by the fraction of the time step with flow (its equation 7:1.6.1).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:1.6, equation 7:1.6.1, p. 439. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=467)
- Penman, H. L. (1948). Natural evaporation from open water, bare soil and grass. *Proceedings of the Royal Society of London, Series A* 193(1032):120–145. [DOI](https://doi.org/10.1098/rspa.1948.0037)
