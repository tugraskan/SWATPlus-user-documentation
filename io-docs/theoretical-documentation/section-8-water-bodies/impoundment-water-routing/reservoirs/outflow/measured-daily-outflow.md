# Measured Daily Outflow

Observed discharge can prescribe a reservoir release when reproducing a period of known operations. Daily records retain day-to-day changes. A monthly or annual average represents a constant daily rate within its period and smooths out peaks and short interruptions.

Prescribed daily, monthly, or annual release volumes $V_{\text{meas}}$ ($\text{m}^3$) are supplied directly to the reservoir water balance. Discharge records reported as mean flow rates in cubic meters per second must be converted to daily cubic meters externally before input.

With the prescribed release acting alone and no lag, actual release is bounded by available water.

$$
V_{\text{out}} = \min\!\bigl(V_{\text{avail}},\,\max(0,V_{\text{meas}})\bigr) \qquad \text{8:1.1.10}
$$

where:

- $V_{\text{out}}$ is actual outflow over the day ($\text{m}^3$).
- $V_{\text{avail}}$ is carried storage plus routed inflow and direct rain minus any prior withdrawals ($\text{m}^3$).
- $V_{\text{meas}}$ is the prescribed daily release volume ($\text{m}^3$).

A reservoir can release less than prescribed on days when it runs short of water. The discharge record supplies water outflow only. Sediment and solute export are calculated from the reservoir's simulated constituent stores.

### Source Code Implementation

**Classification: Direct implementation.** The `meas` decision-table action reads daily, monthly, or annual volumes directly in $\text{m}^3/\text{d}$ (divided by `nstep`) without multiplying by `86400`, and `res_control` caps actual outflow at available storage.

For [`rel`](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) selecting a release table with [`option = "meas"`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md), [`dtbl_res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_res_read.f90#L90-L96) resolves [`file_pointer`](../../../../../introduction-1/decision-tables/res_rel.dtl/file_pointer.md) against [`recall_db.rec`](../../../../../introduction-1/point-sources-and-inlets/recall_db.rec/README.md) names and stores the matching row index as `act_typ`, which indexes the `recall.rec` array directly (so the `recall.rec` numeric ID must match that row position). [`recall_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L163-L172) loads daily, monthly, and annual records into `recall%hd` without rate-to-volume conversion, and [`res_hydro.f90#L229-L240`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L229-L240) adds the daily (`typ=1`), monthly (`typ=2`), or annual (`typ=3`) volume (divided by `nstep`) to `ht2%flo` and floors `ht2%flo` at `0.`.

After optional lag smoothing ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L146-L161)), [`res_control.f90#L181-L185`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L181-L185) deducts outflow and bounds it to available water after precipitation:

```fortran
        res(jres)%flo = res(jres)%flo - ht2%flo
        if (res(jres)%flo < 0.) then
          ht2%flo = ht2%flo + res(jres)%flo
          res(jres)%flo = 0.
        end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Prescribed volume $V_{\text{meas}}$ | `recall(irel)%hd(...)%flo` | [recall.rec](../../../../../introduction-1/point-sources-and-inlets/recall.rec/README.md) (`typ = 1, 2, 3`) supplied directly in m³/d |
| Available storage $V_{\text{avail}}$ | `res(jres)%flo` before outflow | Carried storage plus inflow and precipitation less withdrawals (m³) |
| Actual outflow $V_{\text{out}}$ | `ht2%flo` after cap | Requested release floored at `0.` and bounded by `res(jres)%flo` (m³) |

### Changes from SWAT 2009

SWAT 2009 Eq. 8:1.1.8 configured separate daily and monthly measured-release methods and converted input discharge from cubic meters per second using `86400`. SWAT+ uses the `meas` decision-table action to read daily volumes directly from `recall` records without applying a rate-to-volume conversion.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, Texas Water Resources Institute, Technical Report No. 406, §8:1.1.5, Eq. 8:1.1.8. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=548)
