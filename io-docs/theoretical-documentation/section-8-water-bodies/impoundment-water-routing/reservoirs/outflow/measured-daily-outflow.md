# Measured Daily Outflow

Observed discharge can prescribe a reservoir release when reproducing a period of known operations. Daily records retain day-to-day changes. A monthly or annual average represents a constant daily rate within its period and smooths out peaks and short interruptions.

If observations are reported as mean discharge in cubic metres per second, convert them to a volume for one day.

$$
V_{\text{meas}} = 86400 q_{\text{obs}} \qquad \text{8:1.1.10}
$$

where $V_{\text{meas}}$ is prescribed release volume for one day ($\text{m}^3$), $q_{\text{obs}}$ is observed mean discharge ($\text{m}^3\,\text{s}^{-1}$), and 86400 is the number of seconds in a day.

With the prescribed release acting alone and no lag, actual release is bounded by available water.

$$
V_{\text{out}} = \min\!\bigl(V_{\text{avail}},\,\max(0,V_{\text{meas}})\bigr) \qquad \text{8:1.1.11}
$$

where $V_{\text{out}}$ is actual outflow over the day ($\text{m}^3$), $V_{\text{avail}}$ is carried storage plus routed inflow and direct rain minus any prior withdrawals ($\text{m}^3$), and $V_{\text{meas}}$ is the prescribed daily release volume ($\text{m}^3$).

A reservoir can release less than prescribed on days when it runs short of water. The discharge record supplies water outflow only. Sediment and solute export are calculated from the reservoir's simulated constituent stores.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 8:1.1.10 Prescribed release volume $V_{\text{meas}}$ | Changed from unit conversion. `case ("meas")` reads `recall%hd%flo` directly as a daily volume in m³ (divided by `nstep` per action pass), without multiplying by `86400`. |
| 8:1.1.11 Availability cap $V_{\text{out}}$ | Direct in `res_control` after direct precipitation (and after any configured outflow lag smoothing). |

[`dtbl_res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_res_read.f90#L90-L96) resolves `file_pointer` against `recall_db.rec` names and stores the matching row index as `act_typ`, which indexes the `recall.rec` array directly (so the `recall.rec` numeric ID must match that row position). [`recall_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L163-L172) loads daily, monthly, and annual records into `recall%hd` without rate-to-volume conversion. [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L229-L240) selects the daily (`typ=1`), monthly (`typ=2`), or annual (`typ=3`) volume and floors the running release at zero:

```fortran
            case ("meas")
              !! measured outflow or release
              irel = int(d_tbl%act_typ(iac))
              select case (recall(irel)%typ)
              case (1)    !daily
                ht2%flo = ht2%flo + recall(irel)%hd(time%day,time%yrs)%flo / nstep
              case (2)    !monthly
                ht2%flo = ht2%flo + recall(irel)%hd(time%mo,time%yrs)%flo / nstep
              case (3)    !annual
                ht2%flo = ht2%flo + recall(irel)%hd(1,time%yrs)%flo / nstep
              end select
              ht2%flo = max(0.,ht2%flo)
```

After optional lag smoothing ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L146-L161)), [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L180-L185) deducts outflow and bounds it to available water after precipitation:

```fortran
        !! subtract outflow from reservoir storage
        res(jres)%flo = res(jres)%flo - ht2%flo
        if (res(jres)%flo < 0.) then
          ht2%flo = ht2%flo + res(jres)%flo
          res(jres)%flo = 0.
        end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Prescribed volume $V_{\text{meas}}$ | `recall(irel)%hd(...)%flo` | [recall.rec](../../../../../introduction-1/point-sources-and-inlets/recall.rec/README.md) (`typ = 1, 2, 3`) supplied directly in m³/d |
| Observed discharge $q_{\text{obs}}$ | No separate code variable | Converted externally to daily m³ before input in `recall.rec` (vs. `86400` s/d) |
| Available storage $V_{\text{avail}}$ | `res(jres)%flo` before outflow | Carried storage plus inflow and precipitation less withdrawals (m³) |
| Actual outflow $V_{\text{out}}$ | `ht2%flo` after cap | Requested release floored at `0.` and bounded by `res(jres)%flo` (m³) |
| Release action & pointer | `option = "meas"`, `file_pointer` | [option](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md), [file_pointer](../../../../../introduction-1/decision-tables/res_rel.dtl/file_pointer.md) matching [recall_db.rec](../../../../../introduction-1/point-sources-and-inlets/recall_db.rec/README.md), linked via [rel](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) |

### Changes from SWAT 2009

SWAT 2009 configured separate daily and monthly measured-release methods and converted input discharge from cubic metres per second. SWAT+ uses the `meas` decision-table action for daily, monthly, or annual `recall` records and takes the daily volume directly from the record.
