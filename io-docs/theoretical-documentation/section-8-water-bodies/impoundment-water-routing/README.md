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

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| Network reservoirs ([Reservoirs](reservoirs/README.md)) | Direct sequential daily balance in `res_control` (`8:1.1.1`) across inflow, allocation withdrawals, precipitation, release, evaporation, and seepage. |
| HRU impoundments ([Ponds, Wetlands, and Paddies](ponds-wetlands/README.md)) | Direct HRU-level balance (`8:1.2.1`) split across standing-water evaporation in `et_act`, rainfall/irrigation/seepage/outflow in `wetland_control`, and soil saturation excess in `swr_satexcess`. |

**Network reservoirs.** [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L39-L76) adds routed inflow, invokes `wallo_control` when the reservoir is a point of diversion, updates the 60-month inflow/demand history, evaluates release, and updates precipitation, evaporation, seepage, storage, and surface area (see [Reservoirs](reservoirs/README.md) and component pages). Before the reservoir becomes operational, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L259-L263) passes incoming flow and constituents through unchanged:

```fortran
      else
        !! reservoir has not been constructed yet
        ob(icmd)%hd(1) = ob(icmd)%hin
        if (cs_db%num_tot > 0) obcs(icmd)%hd(1) = obcs(icmd)%hin(1)
      end if
```

**HRU impoundments.** Following wetland dispatch in [Water Bodies](../README.md), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L344-L352) sets soil infiltration `inflpcp` from wetland seepage when `ires > 0`:

```fortran
        !! compute effective rainfall (amount that percs into soil)
        if (ires > 0) then
          !! for wetland use seepage into soil from ponded water
          inflpcp = hru(j)%water_seep
        else
          !! no wetland (no ponded water)
          inflpcp = precip_eff - surfq(j)
        end if
        inflpcp = Max(0., inflpcp)
```

[`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L69-L213) adds rainfall and irrigation, deducts seepage, evaluates paddy weir or decision-table outflow, and runs sediment settling; [`swr_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L71-L92) handles saturation excess during soil routing.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Net daily storage change $\Delta V$ | End minus start `res(jres)%flo` or `wet(j)%flo` | [Reservoirs](reservoirs/README.md) (`res_control`); [Ponds, Wetlands, and Paddies](ponds-wetlands/README.md) (`wetland_control`) (m³) |
| Daily volume gains $V_{\text{gain}}$ | `ht1%flo`, `precip`, irrigation, run-on, groundwater gain | Upstream inflow, direct rain, paddy irrigation, and soil/groundwater return (m³) |
| Daily volume losses $V_{\text{loss}}$ | `ht2%flo`, `evap`, `seep`, `wallo_withdraw` | Downstream release/outflow, evaporation, bed seepage, and withdrawals (m³) |
| Reservoir & wetland inputs | `reservoir.res`, `wetland.wet` | [reservoir.res](../../../introduction-1/reservoirs/reservoir.res/README.md) and [wetland.wet](../../../introduction-1/wetlands/wetland.wet/README.md) |
| Release rule inputs | `res_rel.dtl`, `res_conds.dat` | [res_rel.dtl](../../../introduction-1/decision-tables/res_rel.dtl/README.md); [res_conds.dat](../../../introduction-1/reservoirs/res_conds.dat/README.md) ([res_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L118-L136)) |

### Changes from SWAT 2009

SWAT 2009 described four reservoir release methods and separate pond and wetland rules. SWAT+ uses configurable release actions for its reservoir decision-table path and for non-paddy wetlands. It also provides an alternate reservoir condition-table path and a scheduled weir path for rice paddies. The water balance still accounts for the same basic gains and losses, but HRU soil routing now receives infiltration from the ponded store.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Chapter 8:1 gives the original reservoir and local impoundment water balances and release methods. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=543)
