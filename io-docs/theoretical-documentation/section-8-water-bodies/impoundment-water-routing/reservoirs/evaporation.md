# Evaporation

Evaporation transfers water from the reservoir surface to the atmosphere. The reservoir evaporation coefficient scales potential evapotranspiration, which represents atmospheric demand, to the open-water surface. Multiplying the resulting depth by the area carried into the day gives the potential daily volume loss.

$$
V_{\text{pot}} = 10 \eta_{\text{res}} E_0 SA \qquad \text{8:1.1.6}
$$

where $V_{\text{pot}}$ is potential evaporation volume over one day ($\text{m}^3$), $\eta_{\text{res}}$ is the dimensionless evaporation coefficient, $E_0$ is potential evapotranspiration depth accumulated over that day ($\text{mm}$), and $SA$ is water surface area ($\text{ha}$). The factor of 10 converts a millimetre over a hectare to cubic metres.

$$
V_{\text{evap}} = \min(V_{\text{avail}}, V_{\text{pot}})
$$

where $V_{\text{evap}}$ is actual evaporation over one day ($\text{m}^3$), $V_{\text{avail}}$ is storage after inflow, any withdrawals, direct precipitation, and outflow ($\text{m}^3$), and $V_{\text{pot}}$ is potential evaporation volume ($\text{m}^3$).

The cap lets the reservoir empty without incurring a water deficit. Evaporation removes pure water, leaving sediment and dissolved mass behind in the evaporation step. As long as water remains, the same dissolved mass in less water means a higher concentration.

### Source Code Implementation

[`res_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_hyd.f90#L57-L60) substitutes `0.6` for `evap_co <= 0.`. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L170) computes potential evaporation from `evrsv`, station `pet` and `area_ha`. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L180-L199) deducts and caps evaporation after outflow and before seepage. The evaporation block updates water volume only. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L208-L215) then calls the separate nutrient routine, which clears stored water and nutrients below its dry threshold of `1.e-6` m³ in [`res_nutrient.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L33-L38).

| Input | How SWAT+ uses it |
| --- | --- |
| [`evap_co`](../../../../introduction-1/reservoirs/hydrology.res/evap_co.md) | Reservoir evaporation factor $\eta_{\text{res}}$ (reset to `0.6` if $\le 0$) |
| [`area_ps`](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md) | Shapes the area-volume curve supplying $SA$ for daily evaporation |
| [`area_es`](../../../../introduction-1/reservoirs/hydrology.res/area_es.md) | Shapes the area-volume curve supplying $SA$ for daily evaporation |
