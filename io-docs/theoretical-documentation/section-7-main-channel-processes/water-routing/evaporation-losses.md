# Evaporation Losses

Evaporation transfers water from the stream surface to the atmosphere. Daily potential evapotranspiration describes atmospheric demand as an equivalent water depth. An empirical reach coefficient scales that depth for the open-water surface. The calculation represents the exposed surface as reach length times bankfull top width, so the same area is used at shallow and bankfull stages.

$$
V_{\text{pot}} = \eta_{\text{ch}} E_0 L W_{\text{bf}}
$$

where:

- $V_{\text{pot}}$ is the potential evaporation volume over one day ($\text{m}^3$).
- $\eta_{\text{ch}}$ is the dimensionless reach evaporation coefficient.
- $E_0$ is the potential evapotranspiration depth accumulated over that day ($\text{mm}$).
- $L$ is the reach length ($\text{km}$).
- $W_{\text{bf}}$ is the bankfull top width ($\text{m}$).

Converting the reach length to metres and the evaporation depth to metres introduces reciprocal factors of 1,000. The resulting volume is limited to the water still in the main channel.

$$
V_{\text{evap}} = \min(V_{\text{avail}}, V_{\text{pot}})
$$

where $V_{\text{evap}}$ is the actual evaporation volume over one day ($\text{m}^3$), $V_{\text{avail}}$ is the water remaining in the main channel after outflow routing and [transmission loss](transmission-losses.md) ($\text{m}^3$), and $V_{\text{pot}}$ is the potential daily evaporation volume ($\text{m}^3$).

Channel evaporation, like [reservoir evaporation](../../section-8-water-bodies/impoundment-water-routing/reservoirs/evaporation.md), removes pure water and leaves suspended sediment and dissolved solute mass in storage during the evaporation step. If water remains, the same dissolved mass occupies a smaller volume and its concentration rises.

### Source Code Implementation

After transmission loss, [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L210-L225) applies evaporation when `ch_stor(jrch)%flo > 1.e-6` m³. The assignment at line 216 uses `sd_ch(jrch)%chl` and `sd_ch(jrch)%chw` to compute `topw` as an area in square metres. The stage-dependent area assignment is commented out.

```fortran
          topw = 1000. * sd_ch(jrch)%chl * sd_ch(jrch)%chw
```

The next executable lines obtain daily potential evapotranspiration from the object's assigned weather station, cap the loss at available water, and update only `ch_stor(jrch)%flo`.

```fortran
        iwst = ob(icmd)%wst
        !! mm/day * m2 / 1000.
        evap = bsn_prm%evrch * wst(iwst)%weat%pet * topw / 1000.
        evap = Min(evap, ch_stor(jrch)%flo)
        rto = evap / ch_stor(jrch)%flo
        ch_stor(jrch)%flo = (1. - rto) * ch_stor(jrch)%flo
```

The routine stores the daily loss in `ch_wat_d(ich)%evap` and includes it in the end-of-day water balance. During basin initialization, values of `bsn_prm%evrch` below `1.e-6` are reset to `0.60`. [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L224-L231) · [`basin_prm_default.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L30-L33)

| Input | How SWAT+ uses it |
| --- | --- |
| [`evap_adj`](../../../introduction-1/basin-1/parameters.bsn/evap_adj.md) | Dimensionless multiplier $\eta_{\text{ch}}$, stored in `bsn_prm%evrch`. The initialization fallback is `0.60`. |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length $L$ ($\text{km}$), multiplied by 1,000 when computing `topw`. |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Bankfull top width $W_{\text{bf}}$ ($\text{m}$), used as the fixed evaporating width. |

### Changes from SWAT 2009

The SWAT 2009 theory used the width at the water level and scaled the daily loss by the fraction of the time step with flow. [Neitsch et al. (2011), §7:1.6](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=467)

$$
V_{\text{2009}} = \eta_{\text{ch}} E_0 L W f \qquad \text{7:1.6.1}
$$

where:

- $V_{\text{2009}}$ is the SWAT 2009 evaporation volume for the day ($\text{m}^3$).
- $\eta_{\text{ch}}$ is the dimensionless reach evaporation coefficient.
- $E_0$ is the daily potential evaporation depth ($\text{mm}$).
- $L$ is the reach length ($\text{km}$).
- $W$ is the channel width at the water level ($\text{m}$).
- $f$ is the dimensionless flowing fraction, calculated as travel time divided by the time-step length.

SWAT+ uses the full daily atmospheric demand scaled by the reach coefficient, with a fixed bankfull top width and a cap based on water remaining after transmission loss.

### Related literature

- Penman (1948) combined energy balance and atmospheric transport to estimate evaporation from open water using weather observations. This gives physical context for atmospheric demand in the simpler reach calculation above. [Natural Evaporation from Open Water, Bare Soil and Grass](https://doi.org/10.1098/rspa.1948.0037)
