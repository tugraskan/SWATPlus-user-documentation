# Evaporation Losses

Evaporation transfers water from the stream surface to the atmosphere. Daily potential evapotranspiration describes atmospheric demand as an equivalent water depth. An empirical reach coefficient scales that depth for the open-water surface. The calculation represents the exposed surface as reach length times bankfull top width, so the same area is used at shallow and bankfull stages.

$$
V_{\text{pot}} = \eta_{\text{ch}} E_0 L W_{\text{bf}} \qquad \text{7:1.6.1}
$$

where:

- $V_{\text{pot}}$ is the potential evaporation volume over one day ($\text{m}^3$).
- $\eta_{\text{ch}}$ is the dimensionless reach evaporation coefficient.
- $E_0$ is the potential evapotranspiration depth accumulated over that day ($\text{mm}$).
- $L$ is the reach length ($\text{km}$).
- $W_{\text{bf}}$ is the bankfull top width ($\text{m}$).

Converting the reach length to meters and the evaporation depth to meters introduces reciprocal factors of 1,000. The resulting volume is limited to the water still in the main channel.

$$
V_{\text{evap}} = \min(V_{\text{avail}}, V_{\text{pot}}) \qquad \text{7:1.6.2}
$$

where:

- $V_{\text{evap}}$ is the actual evaporation volume over one day ($\text{m}^3$).
- $V_{\text{avail}}$ is the water remaining in the main channel after outflow routing and [transmission loss](transmission-losses.md) ($\text{m}^3$).
- $V_{\text{pot}}$ is the potential evaporation volume over one day ($\text{m}^3$).

Channel evaporation, like [reservoir evaporation](../../section-8-water-bodies/impoundment-water-routing/reservoirs/evaporation.md), removes pure water and leaves suspended sediment and dissolved solute mass in storage during the evaporation step. If water remains, the same dissolved mass occupies a smaller volume and its concentration rises.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:1.6.1 Potential evaporation | $V_{\text{pot}} = \eta_{\text{ch}} E_0 L W_{\text{bf}}$ | **Modified**. Uses the full day and the bankfull width. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L216-L220) |
| 7:1.6.2 Loss limited by available water | $V_{\text{evap}} = \min(V_{\text{avail}}, V_{\text{pot}})$ | **Direct**. Applied to the main-channel water left after transmission loss. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L211-L224) |
| Reach evaporation coefficient | Not an equation | **Direct**. Basin parameter with a fallback applied when the entered value is below 1.e-6. [basin_prm_default.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L32) |

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L211-L224) applies evaporation after transmission loss, only when main-channel storage exceeds 1.e-6 m³. A stage-dependent surface-area branch is commented out ([lines 213–215](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L213-L215)), so the area is always the bankfull rectangle. The code stores it in `topw` as square meters.

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L216)

```fortran
          topw = 1000. * sd_ch(jrch)%chl * sd_ch(jrch)%chw
```

The next lines read daily potential evapotranspiration from the weather station assigned to the channel object, cap the loss at available water, and reduce only the water component of main-channel storage. Sediment and dissolved mass are untouched. The station value read here is a Hargreaves estimate: [climate_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L199-L210) recalculates it for every weather station each day, replacing any measured value. The estimate is at least 0.01 mm. The potential evapotranspiration method selected for HRUs therefore does not change this channel calculation.

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L218-L223)

```fortran
        iwst = ob(icmd)%wst
        !! mm/day * m2 / 1000.
        evap = bsn_prm%evrch * wst(iwst)%weat%pet * topw / 1000.
        evap = Min(evap, ch_stor(jrch)%flo)
        rto = evap / ch_stor(jrch)%flo
        ch_stor(jrch)%flo = (1. - rto) * ch_stor(jrch)%flo
```

The daily value is then stored for output and included in the end-of-day balance. The assignment sits outside the storage test. The local variable is [set to zero at the start of each call](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L71), so a day when the channel is effectively empty records zero evaporation.

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L225)

```fortran
      ch_wat_d(ich)%evap = evap
```

The coefficient has a default of 0.60 in its declaration and is reset to 0.60 during basin initialization if the entered value is below 1.e-6.

[basin_prm_default.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L32)

```fortran
         if (bsn_prm%evrch < 1.e-6) bsn_prm%evrch = 0.60          !! reach evaporation adjustment factor
```

Inputs and state used on this page:

- Surface area: `topw`. Calculated as `1000. * chl * chw` (m²)
- Unit conversion: `1000.`. Built-in constant (mm to m)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Evaporation coefficient $\eta_{\text{ch}}$ | `bsn_prm%evrch` | [evap_adj](../../../introduction-1/basin-1/parameters.bsn/evap_adj.md); 0.60 when entered below 1.e-6 |
| Potential evapotranspiration $E_0$ | `wst(iwst)%weat%pet` | Daily Hargreaves estimate for the weather station (mm) |
| Reach length $L$ | `sd_ch(jrch)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| Bankfull top width $W_{\text{bf}}$ | `sd_ch(jrch)%chw` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) (m) |
| Available water $V_{\text{avail}}$ | `ch_stor(jrch)%flo` | Main-channel water after transmission loss (m³) |
| Actual loss $V_{\text{evap}}$ | `evap` | Calculated (m³); reported as `ch_wat_d(ich)%evap` |
| Potential loss $V_{\text{pot}}$ ($\text{m}^3$) | `evap` before `Min` | Calculated |

### Changes from SWAT 2009

SWAT 2009 used the width at the water level and scaled the daily loss by the fraction of the time step with flow (equation 7:1.6.1). SWAT+ uses the full daily atmospheric demand scaled by the reach coefficient, with a fixed bankfull top width and a cap based on water remaining after transmission loss.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:1.6, Eq. 7:1.6.1 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Penman, H.L. 1948. Natural evaporation from open water, bare soil and grass. _Proceedings of the Royal Society of London. Series A_ 193(1032):120–145. [DOI](https://doi.org/10.1098/rspa.1948.0037).
