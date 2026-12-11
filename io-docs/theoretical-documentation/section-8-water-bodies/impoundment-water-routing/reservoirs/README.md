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

**Classification: Direct daily water balance (8:1.1.1) assembled sequentially across inflow, allocation withdrawal, precipitation, release, evaporation, and seepage.**

[`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L89-L124) initializes water and surface area for reservoirs operational at the start of simulation. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L69) gates operation by `iyres` and `mores`, adds incoming flow `ht1` to `res(jres)`, and invokes `wallo_control` when the reservoir is a water-allocation point of diversion ([`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L101-L108)):

```fortran
      if (time%yrc > res_hyd(jres)%iyres .or. (time%mo >= res_hyd(jres)%mores   &
                                   .and. time%yrc == res_hyd(jres)%iyres)) then
        iob = res_ob(jres)%ob
        iwst = ob(iob)%wst
      
        !! adjust precip and temperature for elevation using lapse rates
        w = wst(iwst)%weat
        if (bsn_cc%lapse == 1) call cli_lapse
        wst(iwst)%weat = w
      
        !! set water body pointer to res
        wbody => res(jres)
        wbody_wb => res_wat_d(jres)
        wbody_prm => res_prm(jres)
      
        !! add incoming flow to reservoir
        res(jres) = res(jres) + ht1

        dom          = time%day_mo
        mon          = time%mo
        end_of_mo    = time%end_mo
        daily_inflow = ht1%flo

        !! if channel is a POD, allocate water for users and adjust flow in channel accordingly
        if (res_ob(jres)%wallo_pod > 0) then
          call wallo_control (res_ob(jres)%wallo_pod)
        end if
```

Before operation starts, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L259-L263) forwards the incoming hydrograph downstream unchanged. Once operational, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L78-L166) updates rolling monthly inflow/demand history, evaluates release via the decision-table ([Outflow](outflow/README.md)) or `ctbl_` condition-table path (skipping `res_sediment` on `ctbl_`), and computes precipitation, evaporation, and seepage ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L175)). [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L199) then updates storage in sequence, capping each deduction at zero, before refreshing surface area ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L201-L206)):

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
