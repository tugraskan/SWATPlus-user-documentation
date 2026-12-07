# Precipitation

Rain falling on the reservoir adds water directly to storage. This is separate from rain falling on the land upstream, which can reach the reservoir later as routed inflow. A millimetre over one hectare contributes ten cubic metres of water.

$$
V_{\text{pcp}} = 10 R_{\text{day}} SA \qquad \text{8:1.1.5}
$$

where $V_{\text{pcp}}$ is daily direct precipitation volume ($\text{m}^3$), $R_{\text{day}}$ is daily precipitation depth ($\text{mm}$), $SA$ is the reservoir water surface area carried into the day ($\text{ha}$), and $10$ converts $\text{mm}\cdot\text{ha}$ to $\text{m}^3$.

The calculation assumes the same rainfall depth across the water surface and holds area fixed during the daily balance. A larger surface collects more water at the same rain depth. If the carried area is zero, this term contributes no water on that day. Rain increases storage without adding sediment or solute mass in this step, so it dilutes any dissolved mass already present.

### Source Code Implementation

[`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L185) computes `res_wat_d(jres)%precip` using `wst(iwst)%weat%precip` and the carried `area_ha`, then adds it to `res(jres)%flo` before deducting and capping outflow. Evaporation and seepage are deducted next, and area is refreshed by [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L187-L206).

When `bsn_cc%lapse == 1`, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L48-L51) calls `cli_lapse`. [`cli_lapse.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_lapse.f90#L20-L35) writes `ob%plaps` and `ob%tlaps`, but the reservoir routine writes the original `w` back to the station. The reservoir water balance therefore uses station precipitation without the computed lapse offset.

| Input | How SWAT+ uses it |
| --- | --- |
| [`area_ps`](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md) | Shapes the area-volume curve determining daily reservoir surface area $SA$ |
| [`area_es`](../../../../introduction-1/reservoirs/hydrology.res/area_es.md) | Anchors the upper end of the area-volume curve determining $SA$ |
| [`vol_ps`](../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) | Principal volume scaling `br1`/`br2` for surface area $SA$ |
| [`vol_es-1`](../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) | Emergency volume scaling `br1`/`br2` for surface area $SA$ |
| [`lapse`](../../../../introduction-1/basin-1/codes.bsn/lapse.md) | Ignored for reservoirs: `cli_lapse` runs in `res_control`, but `ob%plaps`/`ob%tlaps` are never applied to `w` |
