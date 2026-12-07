# Evaporation Losses

Water exposed at the free surface of a stream reach evaporates at a rate proportional to atmospheric evaporative demand (potential evapotranspiration), an empirical reach evaporation adjustment coefficient, and the water surface area of the reach.

$$V_{\text{evap}} = \min\left(V_{\text{ch}}, \; E_{\text{rch}} \, E_0 \, L \, W_{\text{ch}}\right)$$

where:
- $V_{\text{evap}}$ is daily reach evaporation loss ($\text{m}^3/\text{d}$)
- $V_{\text{ch}}$ is water volume remaining in main-channel storage after routing and transmission loss ($\text{m}^3$)
- $E_{\text{rch}}$ is the dimensionless reach evaporation coefficient
- $E_0$ is daily potential evapotranspiration depth ($\text{mm/d}$)
- $L$ is reach length ($\text{km}$)
- $W_{\text{ch}}$ is channel top width ($\text{m}$, yielding surface area in $\text{m}^2$ via $1000 \, L \, W_{\text{ch}}$ and depth-to-volume conversion $10^{-3}\text{ m/mm}$)

Unlike water-body evaporation, channel evaporation removes pure water from main-channel storage without altering total suspended sediment or dissolved solute mass in the reach (effectively concentrating remaining constituents slightly).

### Source Code Implementation

Reach evaporation is computed at the end of [`ch_rtmusk.f90#L211-L231`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L211-L231) after outflow routing and transmission losses. Note that line 216 sets `topw = 1000. * sd_ch(ich)%chl * sd_ch(ich)%chw` using the fixed bankfull top width `chw` regardless of actual water depth (`wet_perim` and stage-dependent top width are not used). If `bsn_prm%evrch` is configured below $10^{-6}$, [`basin_prm_default.f90#L32`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L32) resets it to `0.60`.

```fortran
        !end if
        iwst = ob(icmd)%wst
        !! mm/day * m2 / 1000.
        evap = bsn_prm%evrch * wst(iwst)%weat%pet * topw / 1000.
        evap = Min(evap, ch_stor(jrch)%flo)
        rto = evap / ch_stor(jrch)%flo
        ch_stor(jrch)%flo = (1. - rto) * ch_stor(jrch)%flo
      end if
      ch_wat_d(ich)%evap = evap
      
      tot_stor(jrch) = ch_stor(jrch) + fp_stor(jrch)

      !! check water balance at end of day
      sum_outflo = ht2%flo
      inout = sum_inflo - sum_outflo - trans_loss - evap
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`evrch`](../../../introduction-1/basin-1/parameters.bsn/evap_adj.md) | Dimensionless reach evaporation multiplier $E_{\text{rch}}$ (default fallback `0.60`) |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length $L$ ($\text{km}$) multiplied by $1000\text{ m/km}$ for surface area |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Bankfull top width $W_{\text{ch}}$ ($\text{m}$) used as fixed evaporating width |
