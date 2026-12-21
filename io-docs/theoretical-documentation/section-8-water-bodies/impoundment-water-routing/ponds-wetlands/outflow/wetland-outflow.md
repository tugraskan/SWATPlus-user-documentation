# Wetland Outflow

For a pond or wetland governed by release rules rather than a paddy weir (see [Paddy Weir and Emergency Spill](paddy-weir-and-emergency-spill.md)), an operating condition can select one or more discharge actions. A drawdown action can release a share of the volume above a reference storage. An emergency action can release all storage above a higher threshold. A fixed-discharge action instead requests a daily volume based on the specified rate.

When the release rules select no action below normal storage, they reproduce the historical no-release case.

$$
V_{\text{out}}=0
\quad \text{for } V<V_{\text{nor}} \qquad \text{8:1.2.25}
$$

where:

- $V_{\text{out}}$ is the daily release ($\text{m}^3$).
- $V$ is current storage ($\text{m}^3$).
- $V_{\text{nor}}$ is normal storage ($\text{m}^3$).

A single drawdown action can reproduce the historical ten-day drawdown when its reference is normal storage and the action applies only between normal and maximum storage.

$$
V_{\text{out}}=\frac{V-V_{\text{nor}}}{10}
\quad \text{for } V_{\text{nor}}\le V\le V_{\text{mx}} \qquad \text{8:1.2.26}
$$

where:

- $V_{\text{out}}$ is the daily release ($\text{m}^3$).
- $V$ is current storage ($\text{m}^3$).
- $V_{\text{nor}}$ is normal storage ($\text{m}^3$).
- $V_{\text{mx}}$ is maximum storage ($\text{m}^3$).
- $10$ is the number of days in the drawdown period.

If the emergency action is selected on its own above maximum storage, with the emergency threshold set to that maximum, it reproduces the historical spill.

$$
V_{\text{out}}=V-V_{\text{mx}}
\quad \text{for } V>V_{\text{mx}} \qquad \text{8:1.2.27}
$$

where:

- $V_{\text{out}}$ is the daily release ($\text{m}^3$).
- $V$ is current storage ($\text{m}^3$).
- $V_{\text{mx}}$ is maximum storage ($\text{m}^3$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:1.2.25 Below-normal rule release | $V_{\text{out}} = 0$ ($V < V_{\text{nor}}$) | **Exact match** when `res_rel.dtl` selects no actions below `pvol` |
| 8:1.2.26 Ten-day drawdown rule | $V_{\text{out}} = (V - V_{\text{nor}}) / 10$ ($V_{\text{nor}} \le V \le V_{\text{mx}}$) | **Exact match in `res_hydro`** (`days` action with `file_pointer = pvol`, `const2 = 1`, `const = 10`, daily step) |
| 8:1.2.27 Emergency spill rule | $V_{\text{out}} = V - V_{\text{mx}}$ ($V > V_{\text{mx}}$) | **Exact match in `res_hydro`** (`ab_emer` action on a daily step when `evol` equals $V_{\text{mx}}$) |

[`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L78-L93) resolves the wetland's `res_rel.dtl` table by name ([rel](../../../../../introduction-1/wetlands/wetland.wet/rel.md)) when hydrology type ([hyd](../../../../../introduction-1/wetlands/wetland.wet/hyd.md)) is not `"paddy"`. For non-paddy wetlands, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L185-L193) evaluates `conditions` and calls `res_hydro` with `pvol_m3` and `evol_m3`, then floors remaining `wet(j)%flo` at zero without capping `ht2%flo` against available storage (see also [Impounded and Depressional Areas](../../../../section-6-management-practices/water-management/impounded-depressional-areas.md)):

```fortran
        !! discharge (ht2) by decision tables
        d_tbl => dtbl_res(irel)
        wbody => wet(j)
        wbody_wb => wet_wat_d(j)
        call conditions (j, irel)
        call res_hydro (j, irel, pvol_m3, evol_m3)
        !! subtract outflow from wetland storage (similar to res_control)
        wet(j)%flo = max(0., wet(j)%flo - ht2%flo)
      end if
```

With one applicable `days` action ([option](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md), [file_pointer](../../../../../introduction-1/decision-tables/res_rel.dtl/file_pointer.md) `= pvol`, `const2 = 1`, `const = 10`) on a daily step, this reproduces the historical 10-day drawdown when `pvol` equals $V_{\text{nor}}$; `ab_emer` reproduces the spill rule when `evol` equals $V_{\text{mx}}$; and selecting no actions leaves `ht2%flo = 0.` below $V_{\text{nor}}$. When `time%step > 1`, `res_hydro` reapplies actions on every substep (`days` divides by `time%step`, whereas `rate` and `ab_emer` do not; see [Fixed-Rate and Inflow-Based Releases](../../reservoirs/outflow/average-annual-release-rate-for-uncontrolled-reservoir.md) and [Drawdown and Emergency Spill Releases](../../reservoirs/outflow/drawdown-and-emergency-spill.md) for the shared action equations: [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L75-L137), [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L190-L224), [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L345-L353)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Daily wetland outflow $V_{\text{out}}$ | `ht2%flo` | Release computed by `res_hydro` ($\text{m}^3$) |
| Standing volume $V$ | `wet(j)%flo` | Active ponded storage entering outlet routing ($\text{m}^3$) |
| Principal / normal storage $V_{\text{nor}}$ | `wet_ob(j)%pvol` (`pvol_m3`) | [dp_ps](../../../../../introduction-1/wetlands/hydrology.wet/dp_ps.md) (or `weir.res` / `op3`; $\text{m}^3$) |
| Maximum / emergency storage $V_{\text{mx}}$ | `wet_ob(j)%evol` (`evol_m3`) | [dp_es](../../../../../introduction-1/wetlands/hydrology.wet/dp_es.md) (floored to `1.2` or `1.1 * pvol` on weir init/schedule; $\text{m}^3$) |

### Changes from SWAT 2009

SWAT 2009 documented separate pond target-storage rules (flood-season and soil-water-dependent target volume with `NDTARG` drawdown, Eqs. 8:1.2.11–8:1.2.13) and wetland rules (no release below normal storage, ten-day drawdown between normal and maximum storage, and emergency spill above maximum storage, Eqs. 8:1.2.14–8:1.2.16). SWAT+ replaces both fixed formulations with configurable `res_rel.dtl` decision tables evaluated by `res_hydro`; matching conditions and actions reproduce the historical wetland cases. [SWAT 2009 theoretical documentation, pp. 524–525](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=553)

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, Texas Water Resources Institute, Technical Report No. 406, §8:1.2.6, Eqs. 8:1.2.11–8:1.2.16. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=553)
