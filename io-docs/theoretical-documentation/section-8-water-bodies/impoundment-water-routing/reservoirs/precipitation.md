# Precipitation

Rain falling on the reservoir adds water directly to storage. This is separate from rain falling on the land upstream, which can reach the reservoir later as routed inflow. A millimetre over one hectare contributes ten cubic metres of water.

$$
V_{\text{pcp}} = 10 R_{\text{day}} SA \qquad \text{8:1.1.5}
$$

where $V_{\text{pcp}}$ is daily direct precipitation volume ($\text{m}^3$), $R_{\text{day}}$ is daily precipitation depth ($\text{mm}$), $SA$ is the reservoir water surface area carried into the day ($\text{ha}$), and $10$ converts $\text{mm}\cdot\text{ha}$ to $\text{m}^3$.

The calculation assumes the same rainfall depth across the water surface and holds area fixed during the daily balance. A larger surface collects more water at the same rain depth. If the carried area is zero, this term contributes no water on that day. Rain increases storage without adding sediment or solute mass in this step, so it dilutes any dissolved mass already present.

### Source Code Implementation

**Classification: Direct implementation.** [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L170) evaluates equation 8:1.1.5 using station precipitation and the carried surface area:

```fortran
        res_wat_d(jres)%precip = 10. * wst(iwst)%weat%precip * res_wat_d(jres)%area_ha
```

After evaluating potential evaporation and seepage, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L178) adds direct precipitation to reservoir storage before deducting and capping outflow, evaporation, and seepage; surface area is refreshed afterward ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L180-L206)):

```fortran
        !! add precip to reservoir storage
        res(jres)%flo = res(jres)%flo + res_wat_d(jres)%precip
```

When `bsn_cc%lapse == 1`, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L48-L51) invokes [`cli_lapse.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_lapse.f90#L20-L35) (which writes `ob%plaps` and `ob%tlaps`), then restores the unlapsed station weather `w`, so reservoir precipitation uses station values without elevation lapse adjustment:

```fortran
        !! adjust precip and temperature for elevation using lapse rates
        w = wst(iwst)%weat
        if (bsn_cc%lapse == 1) call cli_lapse
        wst(iwst)%weat = w
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Direct precipitation $V_{\text{pcp}}$ | `res_wat_d(jres)%precip` | Calculated daily volume added to `res(jres)%flo` (m³) |
| Daily precipitation $R_{\text{day}}$ | `wst(iwst)%weat%precip` | Daily weather-station precipitation (mm; `cli_lapse` offsets when [lapse](../../../../introduction-1/basin-1/codes.bsn/lapse.md) `= 1` are not applied) |
| Water surface area $SA$ | `res_wat_d(jres)%area_ha` | Carried surface area from [Surface Area](surface-area.md) using [area_ps](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md), [area_es](../../../../introduction-1/reservoirs/hydrology.res/area_es.md), [vol_ps](../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md), and [vol_es-1](../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) (ha) |
| Unit conversion | `10.` | Cubic metres per millimetre of depth over one hectare |

### Changes from SWAT 2009

SWAT+ retains equation 8:1.1.5 directly from SWAT 2009, using the surface area carried from the end of the previous day before deducting outflow, evaporation, and seepage ([SWAT 2009 theoretical documentation, §8:1.1.2](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=545)).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, §8:1.1.2, Eq. 8:1.1.5. [SWAT 2009 theory](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=545)
