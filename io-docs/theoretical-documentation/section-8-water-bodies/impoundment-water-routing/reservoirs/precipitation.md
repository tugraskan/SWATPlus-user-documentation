# Precipitation

Rain falling on the reservoir adds water directly to storage. This is separate from rain falling on the land upstream, which can reach the reservoir later as routed inflow. A millimeter over one hectare contributes ten cubic meters of water.

$$
V_{\text{pcp}} = 10 R_{\text{day}} SA \qquad \text{8:1.1.5}
$$

where:

- $V_{\text{pcp}}$ is daily direct precipitation volume ($\text{m}^3$).
- $R_{\text{day}}$ is daily precipitation depth ($\text{mm}$).
- $SA$ is the reservoir water surface area carried into the day ($\text{ha}$).
- $10$ converts $\text{mm}\cdot\text{ha}$ to $\text{m}^3$.

The calculation assumes the same rainfall depth across the water surface and holds area fixed during the daily balance. A larger surface collects more water at the same rain depth. If the carried area is zero, this term contributes no water on that day. Rain increases storage without adding sediment or solute mass in this step, so it dilutes any dissolved mass already present.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Direct precipitation volume | 8:1.1.5 | Direct in `res_control` using station precipitation and carried surface area from the previous day; see known implementation issues below |

Equation 8:1.1.5 is evaluated using station precipitation and the carried surface area:

[res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L170)

```fortran
        res_wat_d(jres)%precip = 10. * wst(iwst)%weat%precip * res_wat_d(jres)%area_ha
```

After evaluating potential evaporation and seepage, direct precipitation is added to reservoir storage before deducting and capping outflow, evaporation, and seepage; surface area is refreshed afterward ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L180-L206)):

[res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L178)

```fortran
        res(jres)%flo = res(jres)%flo + res_wat_d(jres)%precip
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Direct precipitation $V_{\text{pcp}}$ | `res_wat_d(jres)%precip` | Calculated daily volume added to `res(jres)%flo` (m³) |
| Daily precipitation $R_{\text{day}}$ | `wst(iwst)%weat%precip` | Daily weather-station precipitation (mm) |
| Water surface area $SA$ | `res_wat_d(jres)%area_ha` | Carried surface area from [Surface Area](surface-area.md) using [area_ps](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md), [area_es](../../../../introduction-1/reservoirs/hydrology.res/area_es.md), [vol_ps](../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md), and [vol_es](../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) (ha) |
| Unit conversion | `10.` | Cubic meters per millimeter of depth over one hectare |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **No elevation adjustment for reservoir rainfall:** with [lapse](../../../../introduction-1/basin-1/codes.bsn/lapse.md) switched on, [`res_control.f90#L48-L51`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L48-L51) calls [`cli_lapse.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_lapse.f90#L18-L36), which stores offsets in `ob%plaps` and `ob%tlaps`, but never adds them to the weather it uses. Reservoir rainfall is the station value (confirmed by run).

</details>

### Changes from SWAT 2009

- Equation 8:1.1.5 is unchanged from SWAT 2009.
- SWAT+ evaluates precipitation with the surface area carried from the end of the previous day before deducting outflow, evaporation, and seepage.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.1.2, Eq. 8:1.1.5, p. 516. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=545)
