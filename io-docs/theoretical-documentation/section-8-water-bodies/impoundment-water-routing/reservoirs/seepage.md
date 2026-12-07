# Seepage

Water can move from a reservoir into the material beneath it. The simple seepage model treats that loss as vertical drainage at the effective hydraulic conductivity of the bed. It assumes a unit hydraulic gradient and uses the carried water surface area as a proxy for seepage area.

$$
V_{\text{pot}} = 240 K_{\text{res}} SA \qquad \text{8:1.1.7}
$$

where $V_{\text{pot}}$ is potential seepage volume over one day ($\text{m}^3$), $K_{\text{res}}$ is effective bed hydraulic conductivity ($\text{mm h}^{-1}$), and $SA$ is water surface area ($\text{ha}$). The factor of 240 combines 24 hours per day with 10 cubic metres per millimetre over one hectare.

$$
V_{\text{seep}} = \min(V_{\text{avail}}, V_{\text{pot}})
$$

where $V_{\text{seep}}$ is actual seepage over one day ($\text{m}^3$), $V_{\text{avail}}$ is water remaining after inflow, any withdrawals, rain, outflow, and evaporation ($\text{m}^3$), and $V_{\text{pot}}$ is potential daily seepage ($\text{m}^3$).

A spatial groundwater model can instead calculate lateral exchange across connected cells. Water moves toward lower hydraulic head. Net exchange is a loss when the reservoir supplies groundwater and a gain when groundwater supplies the reservoir.

### Source Code Implementation

[`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L175) applies the conductivity formula when `bsn_cc%gwflow == 0` and otherwise calls [`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L36-L89). The cell calculation requires `gw_res_flag == 1`. It uses the difference between configured reservoir-cell elevation and the adjacent active groundwater cell's head. It skips an outward transfer that would exceed storage at this point and limits inward transfer against cell storage. With solute transport enabled, the cell routine also transfers dissolved mass, as shown in [`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L103-L205). The simpler conductivity deduction acts only on water volume.

[`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_reservoir.f90#L210-L217) stores signed net exchange in `res_wat_d%seep`. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L199) applies this exchange after precipitation, outflow, and evaporation. For positive seepage, the final deduction is capped against remaining water. The exchanges have already been booked to the cells, so reducing the final reservoir loss can leave the two sides using different volumes.

| Input | How SWAT+ uses it |
| --- | --- |
| [`k`](../../../../introduction-1/reservoirs/hydrology.res/k.md) | Effective bed hydraulic conductivity $K_{\text{res}}$ ($\text{mm/hr}$) |
| [`gwflow`](../../../../introduction-1/basin-1/codes.bsn/gwflow.md) | Selects 1D conductivity seepage (`0`) or 2D `gwflow_reservoir` (`1`) |
| [`area_ps`](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md) | Shapes the area-volume curve supplying $SA$ for seepage |
| [`area_es`](../../../../introduction-1/reservoirs/hydrology.res/area_es.md) | Shapes the area-volume curve supplying $SA$ for seepage |

### Changes from SWAT 2009

SWAT 2009 used the bed-conductivity loss in equation 8:1.1.7. SWAT+ retains this calculation and offers a groundwater option for head-driven exchange across connected cells.
