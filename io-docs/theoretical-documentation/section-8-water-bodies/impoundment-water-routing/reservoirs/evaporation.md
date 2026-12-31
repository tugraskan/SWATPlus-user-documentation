# Evaporation

Evaporation transfers water from the reservoir surface to the atmosphere. The reservoir evaporation coefficient scales potential evapotranspiration, which represents atmospheric demand, to the open-water surface. Multiplying the resulting depth by the area carried into the day gives the potential daily volume loss.

$$
V_{\text{evap}} = 10 \eta_{\text{res}} E_0 SA \qquad \text{8:1.1.6}
$$

where:

- $V_{\text{evap}}$ is evaporation volume over one day ($\text{m}^3$).
- $\eta_{\text{res}}$ is the dimensionless evaporation coefficient.
- $E_0$ is daily potential evapotranspiration depth ($\text{mm}$).
- $SA$ is the water surface area carried into the day ($\text{ha}$).
- $10$ converts a millimeter over a hectare to cubic meters.

Evaporation cannot exceed the water left in the reservoir after outflow, so the reservoir can empty without incurring a water deficit. Evaporation removes pure water, leaving sediment and dissolved mass behind in the evaporation step. As long as water remains, the same dissolved mass in less water means a higher concentration.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Evaporation volume | 8:1.1.6 | Direct in `res_control` using carried surface area and station PET (`0.6` reader fallback for nonpositive `evrsv`); the loss is then limited to the storage remaining after outflow; see known implementation issues below |

The [reservoir hydrology reader](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_hyd.f90#L60) substitutes `0.6` for a nonpositive evaporation coefficient (`if (res_hyddb(ires)%evrsv <= 0.) res_hyddb(ires)%evrsv = 0.6`), and the [selected hydrology record](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L113-L119) supplies that value to the reservoir.

The potential loss calculation uses the area carried into the day. The area is [initialized from storage](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L123-L124) and [updated after seepage](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L194-L206) for the following day.

[res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L169)

```fortran
        res_wat_d(jres)%evap = 10. * res_hyd(jres)%evrsv * wst(iwst)%weat%pet * res_wat_d(jres)%area_ha
```

Following precipitation and outflow, evaporation is subtracted from available storage; if evaporation makes storage negative, the code subtracts the shortfall from the potential loss and sets storage to zero:

[res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L188-L192)

```fortran
        res(jres)%flo = res(jres)%flo - res_wat_d(jres)%evap
        if (res(jres)%flo < 0.) then
          res_wat_d(jres)%evap = res_wat_d(jres)%evap + res(jres)%flo
          res(jres)%flo = 0.
        end if
```

Evaporation changes the water volume. The separate [nutrient routine](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L33-L38) clears the remaining stored water and nutrients if volume falls below `1.e-6` m³.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Evaporation volume $V_{\text{evap}}$ | `res_wat_d(jres)%evap` | Calculated daily volume in m³, limited to available storage |
| Evaporation coefficient $\eta_{\text{res}}$ | `res_hyd(jres)%evrsv` | [evap_co](../../../../introduction-1/reservoirs/hydrology.res/evap_co.md), with a reader fallback of `0.6` for nonpositive values |
| Daily potential evapotranspiration $E_0$ | `wst(iwst)%weat%pet` | Daily potential evapotranspiration at the reservoir's weather station, in mm |
| Water surface area $SA$ | `res_wat_d(jres)%area_ha` | Carried surface area from [Surface Area](surface-area.md) (ha) |
| Depth–area conversion | `10.` | Cubic meters per millimeter of depth over one hectare |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Reservoirs always use Hargreaves potential evapotranspiration:** the daily climate routine recalculates station PET with Hargreaves for every weather station ([`climate_control.f90#L199-L210`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L199-L210)). This replaces any measured value, whatever PET method is selected (from source reading). See [Reading Measured or Estimated PET](../../../section-2-hydrology/chapter-2-2-evapotranspiration/2-2.2-potential-evapotranspiration/2-2.2.4-reading-measured-or-estimated-pet.md).

</details>

### Changes from SWAT 2009

- Equation 8:1.1.6 is retained, with a `0.6` fallback for nonpositive coefficient inputs.
- SWAT+ limits daily evaporation to the water remaining after outflow.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, Texas Water Resources Institute, Technical Report No. 406, §8:1.1.3, Eq. 8:1.1.6, p. 517. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=546)
