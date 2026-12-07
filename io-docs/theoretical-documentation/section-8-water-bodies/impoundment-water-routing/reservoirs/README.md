# Reservoirs

A reservoir is an impoundment in the channel network. Storing inflow during a flood and releasing it later can reduce the downstream peak and sustain flow after the flood recedes. The principal spillway generally marks the normal operating pool. The volume between the principal and emergency spillways provides additional storage during high flows.

![Figure 8:1.1. Components of a reservoir with floodwater detention features (after Ward and Elliot, 1995).](../../../../.gitbook/assets/Picture1.png)

Conservation of water gives the daily balance for a reservoir without a separate water-supply withdrawal.

$$
V = V_{\text{stored}} + V_{\text{in}} + V_{\text{pcp}} - V_{\text{out}} - V_{\text{evap}} - V_{\text{seep}} \qquad \text{8:1.1.1}
$$

where

- $V$ is end-of-day storage ($\text{m}^3$).
- $V_{\text{stored}}$ is beginning-of-day storage ($\text{m}^3$).
- $V_{\text{in}}$ is incoming routed water over the day ($\text{m}^3$).
- $V_{\text{pcp}}$ is direct precipitation onto the water surface ($\text{m}^3$).
- $V_{\text{out}}$ is the water released downstream ($\text{m}^3$).
- $V_{\text{evap}}$ is loss to the atmosphere ($\text{m}^3$).
- $V_{\text{seep}}$ is net seepage ($\text{m}^3$), positive for loss and negative for groundwater inflow.

A separate withdrawal for water supply reduces the water available for release and other losses. Before a dam begins operation, incoming water passes downstream without reservoir detention.

- [Surface Area](surface-area.md) connects storage to the area exposed to rainfall and evaporation.
- [Precipitation](precipitation.md), [Evaporation](evaporation.md), and [Seepage](seepage.md) describe exchanges with the atmosphere and subsurface.
- [Outflow](outflow/README.md) describes how water is released downstream.

### Source Code Implementation

[`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L89-L124) initializes water and surface area for reservoirs operational at the start of simulation. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L39-L69) gates operation by `iyres` and `mores`, adds `ht1` to storage and invokes `wallo_control` for a reservoir water-allocation point of diversion. [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L101-L108) removes the allocated fraction from reservoir storage. Before operation, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L259-L263) forwards the incoming hydrograph and any tracked constituents.

[`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L78-L124) updates inflow and demand history. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L126-L166) calculates release and applies lag smoothing and `res_sediment` on the decision-table path. The `ctbl_*` path calls `res_rel_conds` and skips `res_sediment`. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L206) adds precipitation, deducts and caps release, evaporation and seepage in that order, then recalculates surface area. The release rules act on storage before that day's direct precipitation. That rain is available when the calculated release is deducted.

| Input | How SWAT+ uses it |
| --- | --- |
| [`reservoir.res`](../../../../introduction-1/reservoirs/reservoir.res/README.md) | Assigns `init`, `hyd`, `rel`, `sed`, and `nut` pointers for each reservoir |
| [`hydrology.res`](../../../../introduction-1/reservoirs/hydrology.res/README.md) | Defines operational start date, principal/emergency volume & area, `k`, `evap_co`, and outflow smoothing lags |
| [`res_rel.dtl`](../../../../introduction-1/decision-tables/res_rel.dtl/README.md) | Decision tables governing reservoir outflow when `rel_tbl == "d"` |
| [`res_conds.dat`](../../../../introduction-1/reservoirs/res_conds.dat/README.md) | Alternative condition-table release rules when `rel_tbl /= "d"` |

### Changes from SWAT 2009

SWAT 2009 selected a reservoir release method with an operating code. SWAT+ assigns the reservoir a release table and can use water-allocation objects for separate withdrawals. The optional groundwater model can also exchange water in both directions across connected reservoir and aquifer cells.

### Related literature

- Ward, A. D., and W. J. Elliot, eds. (1995). *Environmental Hydrology*. CRC Press / Lewis Publishers. Source of the reservoir detention features illustrated above.
