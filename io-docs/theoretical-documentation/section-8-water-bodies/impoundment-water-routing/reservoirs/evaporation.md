# Evaporation

Evaporation transfers water from the reservoir surface to the atmosphere. The reservoir evaporation coefficient scales potential evapotranspiration, which represents atmospheric demand, to the open-water surface. Multiplying the resulting depth by the area carried into the day gives the potential daily volume loss.

$$
V_{\text{pot}} = 10 \eta_{\text{res}} E_0 SA \qquad \text{8:1.1.6}
$$

where $V_{\text{pot}}$ is potential evaporation volume over one day ($\text{m}^3$), $\eta_{\text{res}}$ is the dimensionless evaporation coefficient, $E_0$ is daily potential evapotranspiration depth ($\text{mm}$), and $SA$ is the water surface area carried into the day ($\text{ha}$). The factor of 10 converts a millimetre over a hectare to cubic metres.

$$
V_{\text{evap}} = \min(V_{\text{avail}}, V_{\text{pot}}) \qquad \text{8:1.1.7}
$$

where $V_{\text{evap}}$ is actual evaporation over one day ($\text{m}^3$), $V_{\text{avail}}$ is storage after inflow, any withdrawals, direct precipitation, and outflow ($\text{m}^3$), and $V_{\text{pot}}$ is potential evaporation volume ($\text{m}^3$).

The cap lets the reservoir empty without incurring a water deficit. Evaporation removes pure water, leaving sediment and dissolved mass behind in the evaporation step. As long as water remains, the same dissolved mass in less water means a higher concentration.

### Source Code Implementation

**Classification: Direct implementation.** [res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L192) computes potential evaporation in cubic metres, then limits the loss to the water left after outflow.

The [reservoir hydrology reader](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_hyd.f90#L60) substitutes 0.6 for a nonpositive evaporation coefficient. The [selected hydrology record](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L109-L117) supplies that value to the reservoir.

```fortran
        if (res_hyddb(ires)%evrsv <= 0.) res_hyddb(ires)%evrsv = 0.6
```

The [potential loss calculation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L169) uses the area carried into the day. The area is [initialized from storage](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L118-L125) and [updated after seepage](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L194-L206) for the following day.

```fortran
        !! calculate water balance for day
        res_wat_d(jres)%evap = 10. * res_hyd(jres)%evrsv * wst(iwst)%weat%pet * res_wat_d(jres)%area_ha
```

The [storage update](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L192) adds precipitation and deducts outflow before subtracting evaporation. If evaporation makes storage negative, the code subtracts the shortfall from the potential loss and sets storage to zero. This is equivalent to the minimum in the theory section.

```fortran
        !! add precip to reservoir storage
        res(jres)%flo = res(jres)%flo + res_wat_d(jres)%precip

        !! subtract outflow from reservoir storage
        res(jres)%flo = res(jres)%flo - ht2%flo
        if (res(jres)%flo < 0.) then
          ht2%flo = ht2%flo + res(jres)%flo
          res(jres)%flo = 0.
        end if

        !! subtract evaporation from reservoir storage
        res(jres)%flo = res(jres)%flo - res_wat_d(jres)%evap
        if (res(jres)%flo < 0.) then
          res_wat_d(jres)%evap = res_wat_d(jres)%evap + res(jres)%flo
          res(jres)%flo = 0.
        end if
```

Evaporation changes the water volume. The separate [nutrient routine](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L33-L38) clears the remaining stored water and nutrients if volume falls below `1.e-6` m³.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Evaporation coefficient $\eta_{\text{res}}$ | `res_hyd(jres)%evrsv` | [evap_co](../../../../introduction-1/reservoirs/hydrology.res/evap_co.md), with a reader fallback of `0.6` for nonpositive values |
| Daily potential evapotranspiration $E_0$ | `wst(iwst)%weat%pet` | Daily potential evapotranspiration at the reservoir's weather station, in mm |
| Water surface area $SA$ | `res_wat_d(jres)%area_ha` | Calculated in ha using storage and the area–volume coefficients `br1` and `br2`. The curve uses [area_ps](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md), [area_es](../../../../introduction-1/reservoirs/hydrology.res/area_es.md), [vol_ps](../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md), and [vol_es](../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) |
| Depth–area conversion | `10.` | Cubic metres per millimetre of depth over one hectare |
| Available storage $V_{\text{avail}}$ | `res(jres)%flo` at the start of the evaporation update | Storage in m³ after inflow, any allocation withdrawals, direct precipitation and capped outflow |
| Potential loss $V_{\text{pot}}$ and actual loss $V_{\text{evap}}$ | `res_wat_d(jres)%evap` before and after the cap | Calculated daily volumes in m³, with the actual loss limited to available storage |
| Storage after evaporation | `res(jres)%flo` after the evaporation block | Available storage less the actual loss, floored at `0.` before seepage |

### Changes from SWAT 2009

SWAT+ retains the daily area × potential evapotranspiration × coefficient calculation and uses 0.6 as the fallback for a nonpositive coefficient. Its reservoir water balance explicitly limits the evaporation loss to the water remaining after outflow. [SWAT 2009 theoretical documentation, §8:1.1.3](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=546)

### Related literature

Neitsch et al. (2011), *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, Eq. 8:1.1.6, gives the volume calculation with a coefficient of 0.6. [Technical Report No. 406, p. 517](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=546)
