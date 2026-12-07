# Impoundment Water Routing

Water routing through an impoundment follows conservation of volume. Over a day, storage rises if water entering exceeds water leaving. When outflow is restricted while inflow is high, the impoundment fills and can release that stored water after the inflow recedes.

$$
\Delta V = V_{\text{gain}} - V_{\text{loss}}
$$

where $\Delta V$ is end-of-day storage minus beginning-of-day storage ($\text{m}^3$), $V_{\text{gain}}$ is the total volume added during the day ($\text{m}^3$), and $V_{\text{loss}}$ is the total volume removed during the day ($\text{m}^3$).

Routed inflow and direct rainfall add water. Evaporation and outlet discharge remove it. Bed exchange can be a loss or a gain, depending on the groundwater level and how the impoundment is connected to the subsurface. A water-supply withdrawal reduces reservoir storage, while applied irrigation adds water to a receiving field impoundment.

- [Reservoirs](reservoirs/README.md) gives the network-reservoir balance in equation 8:1.1.1. Spillway elevations define storage thresholds, and a release rule determines the requested downstream discharge.
- [Ponds, Wetlands, and Paddies](ponds-wetlands/README.md) gives the local impoundment balance in equation 8:1.2.1. Soil permeability and storage constrain infiltration, and the outlet determines how much surface water leaves the field.

### Source Code Implementation

**Network reservoirs.** [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L39-L76) adds routed inflow and calls water allocation when the reservoir is a point of diversion. [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L101-L108) deducts the allocated reservoir withdrawal. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L78-L124) records monthly means of daily inflow and demand before release is calculated. Initialization sets the history window to 60 months. [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L37-L51) The decision-table branch evaluates and smooths the release and runs sediment settling. The alternate condition-table branch evaluates release without that smoothing or sediment call. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L126-L166)

[`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L206) uses the carried surface area to compute rain, potential evaporation, and conventional seepage. It adds rain, deducts release, evaporation, and seepage in that order, limits each deduction by the storage available at that step, then recomputes surface area. The release rule sees storage before direct rainfall is added, while the storage limit on actual release includes that rainfall. The groundwater option calls a separate exchange routine.

**HRU impoundments.** [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L269-L307) handles routed run-on before evapotranspiration. The standing-water evaporation step precedes the wetland controller's additions of rainfall and applied irrigation. [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L205) [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L309-L347) [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L69-L97) The wetland controller then determines seepage, deducts it, and computes outflow through the paddy weir or a release decision table. It evaluates sediment settling after the outflow step. [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L99-L139) [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L168-L213) The HRU then passes the seepage depth to soil routing, which can return saturation excess to storage or route it as surface runoff. [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L344-L360) [`swr_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L71-L92)

| Input | How SWAT+ uses it |
| --- | --- |
| [`reservoir.res`](../../../introduction-1/reservoirs/reservoir.res/README.md) | Supplies the named input records for a reservoir on the routing network. |
| [`wetland.wet`](../../../introduction-1/wetlands/wetland.wet/README.md) | Supplies the named input records for HRU surface storage. |
| [`res_rel.dtl`](../../../introduction-1/decision-tables/res_rel.dtl/README.md) | Supplies release decision tables for reservoirs on the decision-table path and for non-paddy wetlands. Paddies use the separately scheduled weir path. |
| [`res_conds.dat`](../../../introduction-1/reservoirs/res_conds.dat/README.md) | Supplies the alternate condition-table release rules for reservoirs. [`res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L118-L136) [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L162-L166) |

### Changes from SWAT 2009

SWAT 2009 described four reservoir release methods and separate pond and wetland rules. SWAT+ uses configurable release actions for its reservoir decision-table path and for non-paddy wetlands. It also provides an alternate reservoir condition-table path and a scheduled weir path for rice paddies. The water balance still accounts for the same basic gains and losses, but HRU soil routing now receives infiltration from the ponded store.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Chapter 8:1 gives the original reservoir and local impoundment water balances and release methods. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=543)
