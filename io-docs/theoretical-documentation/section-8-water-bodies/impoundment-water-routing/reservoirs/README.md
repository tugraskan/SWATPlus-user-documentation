# Reservoirs

A reservoir is an impoundment in the routing network, usually on a channel. No distinction is made between naturally-occurring and man-made structures. Storing inflow during a flood and releasing it later can reduce the downstream peak and sustain flow after the flood recedes. The principal spillway generally marks the normal operating pool. The volume between the principal and emergency spillways provides additional storage during high flows.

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

A separate withdrawal for water supply reduces the water available for release and other losses. Before a dam begins operation, incoming water passes downstream without detention.

- [Surface Area](surface-area.md) connects storage to the area exposed to rainfall and evaporation.
- [Precipitation](precipitation.md), [Evaporation](evaporation.md), and [Seepage](seepage.md) describe exchanges with the atmosphere and subsurface.
- [Outflow](outflow/README.md) describes how water is released downstream.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily reservoir water balance | 8:1.1.1 | Applied in steps: inflow, any withdrawal, then precipitation, outflow, evaporation, and seepage; each loss is cut back so storage cannot fall below zero; see known implementation issues below |

The year and month that operation begins come from [hydrology.res](../../../../introduction-1/reservoirs/hydrology.res/README.md). A reservoir operating from the start of the simulation begins with the fraction of its principal spillway volume set in [om_water.ini](../../../../introduction-1/initialization/om_water.ini/README.md); one built during the simulation starts empty.

Once the reservoir is operational, the day's incoming flow is added to storage:

[res_control.f90#L58-L59](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L58-L59)

```fortran
        !! add incoming flow to reservoir
        res(jres) = res(jres) + ht1
```

A water-allocation withdrawal, if any, is taken next ([`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109)). The release is then found from the storage at that point ([Outflow](outflow/README.md)). Precipitation, evaporation, and seepage volumes use the surface area left from the previous day. Storage is updated in this order:

[res_control.f90#L177-L199](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L199)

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

        !! subtract seepage from reservoir storage
        res(jres)%flo = res(jres)%flo - res_wat_d(jres)%seep
        if (res(jres)%flo < 0.) then
          res_wat_d(jres)%seep = res_wat_d(jres)%seep + res(jres)%flo
          res(jres)%flo = 0.
        end if
```

[Surface Area](surface-area.md) is then recalculated for the next day.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Start and end storage $V_{\text{stored}}, V$ | `res(jres)%flo` before/after balance | Initialized in `res_initial`, updated daily (m³) |
| Incoming flow $V_{\text{in}}$ | `ht1%flo` | Routed upstream inflow (`ob(icmd)%hin%flo`, m³) |
| Direct precipitation $V_{\text{pcp}}$ | `res_wat_d(jres)%precip` | [Precipitation](precipitation.md) using [Surface Area](surface-area.md) (m³) |
| Downstream release $V_{\text{out}}$ | `ht2%flo` after cap | [Outflow](outflow/README.md) via [res_rel.dtl](../../../../introduction-1/decision-tables/res_rel.dtl/README.md) or [res_conds.dat](../../../../introduction-1/reservoirs/res_conds.dat/README.md) (m³) |
| Evaporation loss $V_{\text{evap}}$ | `res_wat_d(jres)%evap` after cap | [Evaporation](evaporation.md) (m³) |
| Net seepage $V_{\text{seep}}$ | `res_wat_d(jres)%seep` after cap | [Seepage](seepage.md) (m³; positive = loss, negative = groundwater gain) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Reservoir with no inflow is never calculated:** [`command.f90#L312-L316`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L312-L316) calls `res_control` only when `ob(icmd)%rcv_tot > 0`. A reservoir with no incoming connection gets no rain and has no evaporation, seepage, or release (from source reading).
* **Withdrawals can go below the minimum storage:** [`wallo_withdraw.f90#L100-L109`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109) uses the minimum only to decide whether a withdrawal may start. The amount withdrawn is not limited to the water above that minimum (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 chose a release method with an operating code. SWAT+ uses the release table named in [reservoir.res](../../../../introduction-1/reservoirs/reservoir.res/README.md).
- Water-supply withdrawals are handled by [water allocation](../../../../introduction-1/water-allocation/README.md) objects.
- With the groundwater flow module on, water can move in either direction between a reservoir and the aquifer.

### Related literature

- Ward, A. D., and W. J. Elliot, eds. (1995). *Environmental Hydrology*. CRC Press / Lewis Publishers. Source of the reservoir detention features illustrated above.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 8:1.1, equation 8:1.1.1, p. 515. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=544)
