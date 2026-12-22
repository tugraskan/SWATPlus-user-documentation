# Reservoirs

A reservoir is an impoundment in the channel network. No distinction is made between naturally-occurring and man-made structures. Storing inflow during a flood and releasing it later can reduce the downstream peak and sustain flow after the flood recedes. The principal spillway generally marks the normal operating pool. The volume between the principal and emergency spillways provides additional storage during high flows.

![Figure 8:1-1: Components of a reservoir with floodwater detention features (after Ward and Elliot, 1995).](../../../../.gitbook/assets/Figure_8-1-1.svg)

Conservation of water gives the daily balance for a reservoir without a separate water-supply withdrawal.

$$
V = V_{\text{stored}} + V_{\text{in}} + V_{\text{pcp}} - V_{\text{out}} - V_{\text{evap}} - V_{\text{seep}} \qquad \text{8:1.1.1}
$$

where:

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

**Classification: Direct daily water balance (8:1.1.1) assembled sequentially across inflow, allocation withdrawal, precipitation, release, evaporation, and seepage.**

[`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L89-L124) initializes water and surface area for reservoirs operational at the start of simulation. Once operational ([`res_control.f90#L43-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L44)), [`res_control.f90#L58-L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L58-L59) adds incoming flow `ht1` to `res(jres)`, followed by an optional water-allocation withdrawal when the reservoir is a point of diversion ([`res_control.f90#L67-L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L67-L69), [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L101-L108)):

```fortran
        !! add incoming flow to reservoir
        res(jres) = res(jres) + ht1
```

Before operation starts, incoming flow passes downstream unchanged ([Reservoir Outflow](outflow/README.md)). Once operational, after evaluating release ([Outflow](outflow/README.md)) and daily rates ([`res_control.f90#L169-L175`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L169-L175)), [`res_control.f90#L177-L199`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L199) updates storage in priority order — adding [Precipitation](precipitation.md), then deducting and zero-capping [Outflow](outflow/README.md), [Evaporation](evaporation.md), and [Seepage](seepage.md) in sequence — before refreshing [Surface Area](surface-area.md) for the next day.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Start and end storage $V_{\text{stored}}, V$ | `res(jres)%flo` before/after balance | Initialized in `res_initial`, updated daily (m³) |
| Incoming flow $V_{\text{in}}$ | `ht1%flo` | Routed upstream inflow (`ob(icmd)%hin%flo`, m³) |
| Direct precipitation $V_{\text{pcp}}$ | `res_wat_d(jres)%precip` | [Precipitation](precipitation.md) using [Surface Area](surface-area.md) (m³) |
| Downstream release $V_{\text{out}}$ | `ht2%flo` after cap | [Outflow](outflow/README.md) via [res_rel.dtl](../../../../introduction-1/decision-tables/res_rel.dtl/README.md) or [res_conds.dat](../../../../introduction-1/reservoirs/res_conds.dat/README.md) (m³) |
| Evaporation loss $V_{\text{evap}}$ | `res_wat_d(jres)%evap` after cap | [Evaporation](evaporation.md) (m³) |
| Net seepage $V_{\text{seep}}$ | `res_wat_d(jres)%seep` after cap | [Seepage](seepage.md) (m³; positive = loss, negative = groundwater gain) |
| Reservoir pointers & hydrology | `reservoir.res`, `hydrology.res` | [reservoir.res](../../../../introduction-1/reservoirs/reservoir.res/README.md) and [hydrology.res](../../../../introduction-1/reservoirs/hydrology.res/README.md) |

### Changes from SWAT 2009

SWAT 2009 selected a reservoir release method with an operating code. SWAT+ assigns the reservoir a release table and can use water-allocation objects for separate withdrawals. The optional groundwater model can also exchange water in both directions across connected reservoir and aquifer cells.

### Related literature

- Ward, A. D., and W. J. Elliot, eds. (1995). *Environmental Hydrology*. CRC Press / Lewis Publishers. Source of the reservoir detention features illustrated above.
