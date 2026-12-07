# Evaporation

Potential evaporation from an open reservoir surface is proportional to atmospheric potential evapotranspiration $E_0$, an empirical reservoir evaporation coefficient $\eta_{\text{res}}$, and the water surface area $SA$:

$$V_{\text{evap}} = \min\left(V_{\text{avail}}, \; 10 \, \eta_{\text{res}} \, E_0 \, SA\right)$$

where:
- $V_{\text{evap}}$ is actual daily reservoir evaporation volume ($\text{m}^3$)
- $V_{\text{avail}}$ is storage remaining after inflow, precipitation, and outflow deductions ($\text{m}^3$)
- $\eta_{\text{res}}$ is dimensionless reservoir evaporation coefficient
- $E_0$ is daily potential evapotranspiration depth ($\text{mm/d}$)
- $SA$ is reservoir water surface area ($\text{ha}$)

Reservoir evaporation removes pure water without removing dissolved nutrients, salts, or suspended sediment mass.

### Source Code Implementation

If the user supplies `evap_co <= 0.`, [`res_read_hyd.f90#L60`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_hyd.f90#L60) substitutes a default of `0.6`. Inside [`res_control.f90#L169-L192`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L169-L192), line 169 evaluates `10. * res_hyd(jres)%evrsv * wst(iwst)%weat%pet * res_wat_d(jres)%area_ha`, and lines 187–192 deduct it after `ht2%flo` outflow, truncating `res_wat_d(jres)%evap` to available storage if `res(jres)%flo` drops below zero.

```fortran
        !! subtract evaporation from reservoir storage
        res(jres)%flo = res(jres)%flo - res_wat_d(jres)%evap
        if (res(jres)%flo < 0.) then
          res_wat_d(jres)%evap = res_wat_d(jres)%evap + res(jres)%flo
          res(jres)%flo = 0.
        end if
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`evap_co`](../../../../introduction-1/reservoirs/hydrology.res/evap_co.md) | Reservoir evaporation factor $\eta_{\text{res}}$ (reset to `0.6` if $\le 0$) |
| [`area_ps`](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md) | Shapes the area-volume curve supplying $SA$ for daily evaporation |
| [`area_es`](../../../../introduction-1/reservoirs/hydrology.res/area_es.md) | Shapes the area-volume curve supplying $SA$ for daily evaporation |
