# Drawdown and Emergency Spill Releases

Drawdown rules release a fraction of storage above a reference level over a specified number of days, while emergency spill rules release excess volume above the emergency spillway. The equations below give the requested release for one daily action acting alone; the [outflow water balance](README.md) limits final release to available water.

A drawdown rule releases a fraction of the water above a reference storage. The reference can be zero or a selected fraction of principal or emergency spillway storage. Increasing the drawdown time reduces the daily share.

$$
V_{\text{draw}} = \frac{V - V_{\text{ref}}}{N_d} \qquad \text{8:1.1.12}
$$

where:

- $V_{\text{draw}}$ is requested daily release ($\text{m}^3$).
- $V$ is storage after inflow and withdrawals but before rain ($\text{m}^3$).
- $V_{\text{ref}}$ is reference storage ($\text{m}^3$).
- $N_d$ is the positive drawdown time expressed as a number of days.

A combined rule adds a fixed share of principal storage. A release is never negative.

$$
V_{\text{draw+rate}} = \frac{V - V_{\text{ref}}}{N_d} + \frac{P}{100} V_{\text{pr}} \qquad \text{8:1.1.13}
$$

where:

- $V_{\text{draw+rate}}$ is requested daily release ($\text{m}^3$).
- $V$ is current storage ($\text{m}^3$).
- $V_{\text{ref}}$ is nonnegative reference storage ($\text{m}^3$).
- $N_d$ is the positive drawdown time expressed as a number of days.
- $P$ is a daily percentage of principal storage (%).
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$).

The combined rule can use zero, a full spillway volume, or a reference derived from the storage band between the spillways. A reference storage is never negative.

$$
V_{\text{ref}} = \begin{cases}
V_{\text{pr}} + (V_{\text{em}} - V_{\text{pr}})x & \text{fraction above principal storage}\\
(V_{\text{em}} - V_{\text{pr}})x & \text{scaled band}\\
(V_{\text{em}} - V_{\text{pr}}) + x & \text{band shifted upward}\\
(V_{\text{em}} - V_{\text{pr}}) - x & \text{band shifted downward}\\
(V_{\text{em}} - V_{\text{pr}})/x & \text{divided band}
\end{cases} \qquad \text{8:1.1.14}
$$

where:

- $V_{\text{ref}}$ is reference storage ($\text{m}^3$).
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$).
- $V_{\text{em}}$ is emergency spillway storage ($\text{m}^3$).
- $x$ is the factor (dimensionless for scaling and division, $\text{m}^3$ for shifting, and nonzero for division).

A separate emergency spill action requests the entire excess above emergency storage.

$$
V_{\text{spill}} = \max(0, V - V_{\text{em}}) \qquad \text{8:1.1.15}
$$

where:

- $V_{\text{spill}}$ is requested daily spill ($\text{m}^3$).
- $V$ is current storage ($\text{m}^3$).
- $V_{\text{em}}$ is emergency spillway storage ($\text{m}^3$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Drawdown | 8:1.1.12 | Direct in `res_hydro` (`case ("days")`), dividing by `const * nstep`; see known implementation issues below |
| Combined drawdown and rate | 8:1.1.13, 8:1.1.14 | Direct in `res_hydro` (`dyrt`, `dyrt1`); see known implementation issues below |
| Emergency spill | 8:1.1.15 | Direct in `res_hydro` (`case ("ab_emer")`); see known implementation issues below |

All volume above emergency storage is released when `wbody%flo > evol_m3`:

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L120-L122)

```fortran
            case ("ab_emer")
              !! release all volume above emergency
              if (wbody%flo > evol_m3) ht2%flo = ht2%flo + (wbody%flo - evol_m3)
```

For `days`, drawdown above `b_lo` (from `null`, `pvol`, or `evol` scaled by `const2`) is divided by `const * nstep`, and the running `ht2%flo` total is floored at zero:

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L124-L135)

```fortran
            case ("days")
              !! release based on drawdown days
              select case (dtbl_res(id)%act(iac)%file_pointer)
                case ("null")
                  b_lo = 0.
                case ("pvol")
                  b_lo = pvol_m3 * d_tbl%act(iac)%const2
                case ("evol")
                  b_lo = evol_m3 * d_tbl%act(iac)%const2
              end select
              ht2%flo = ht2%flo + (wbody%flo - b_lo) / d_tbl%act(iac)%const / nstep
              ht2%flo = max(0.,ht2%flo)
```

Similarly, `dyrt` ([`res_hydro.f90#L139-L152`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L139-L152)) adds drawdown above full `null`, `pvol`, or `evol` to `const2 * pvol_m3 / 100. / nstep`. For `dyrt1`, `b_lo` is derived from a release-table condition (`con1`, `con2`, `con3`) using `lim_const` with operators `=`, `*`, `+`, `-`, and `/`:

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L154-L180)

```fortran
            case ("dyrt1")
              !for base volume for drawdown days, use condition associated with action
              select case (d_tbl%act(iac)%file_pointer)
                case ("con1")
                  ic = 5    !NAM setup
                case ("con2")
                  ic = 4    !NAM setup
                case ("con3")
                  ic = 3    !NAM setup
              end select
              !perform operation on target variable to get target
              select case ((d_tbl%cond(ic)%lim_op))
              case ('=')
                b_lo = pvol_m3 + (evol_m3 - pvol_m3) * d_tbl%cond(ic)%lim_const
              case ("*")
                b_lo = (evol_m3 - pvol_m3) * d_tbl%cond(ic)%lim_const
              case ("+")
                b_lo = (evol_m3 - pvol_m3) + d_tbl%cond(ic)%lim_const
              case ("-")
                b_lo = (evol_m3 - pvol_m3) - d_tbl%cond(ic)%lim_const
              case ("/")
                b_lo = (evol_m3 - pvol_m3) / d_tbl%cond(ic)%lim_const
              end select
              b_lo = max (0., b_lo)
              ht2%flo = ht2%flo + (wbody%flo - b_lo) / d_tbl%act(iac)%const +           &
                                         d_tbl%act(iac)%const2 * pvol_m3 / 100. / nstep
              ht2%flo = max(0.,ht2%flo)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Requested releases $V_{\text{draw}}, V_{\text{draw+rate}}, V_{\text{spill}}$ | `ht2%flo` increment | Computed in `res_hydro` per selected [option](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) via [rel](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) (m³) |
| Current storage $V$ | `wbody%flo` | Reservoir storage including inflow less withdrawals (m³) |
| Principal and emergency storage $V_{\text{pr}}, V_{\text{em}}$ | `pvol_m3`, `evol_m3` | [vol_ps](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) and [vol_es](../../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) (m³) |
| Reference storage $V_{\text{ref}}$ | `b_lo` | Built from `null`/`pvol`/`evol` ([file_pointer](../../../../../introduction-1/decision-tables/res_rel.dtl/file_pointer.md)) and `const2` (`days`) or condition rows 5/4/3 (`dyrt1`) |
| Drawdown time $N_d$ | `d_tbl%act(iac)%const` | [const](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) (d) |
| Condition factor $x$ | `d_tbl%cond(ic)%lim_const` | [lim_const](../../../../../introduction-1/decision-tables/res_rel.dtl/lim_const.md) of condition row 5, 4, or 3 (`dyrt1`) |
| Secondary rate $P$ | `d_tbl%act(iac)%const2` | [const2](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) (percent of $V_{\text{pr}}$ for `dyrt`/`dyrt1`; also `days` base multiplier) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Releases are multiplied in sub-daily runs:** the emergency spill ([`res_hydro.f90#L120-L122`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L120-L122)) and the drawdown part of `dyrt` and `dyrt1` ([`res_hydro.f90#L150-L151`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L150-L151), [`res_hydro.f90#L178-L179`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L178-L179)) are added in full on every time step (from source reading).
* **`dyrt1` reads fixed rows:** `con1`, `con2`, and `con3` always take the factor from condition rows 5, 4, and 3 of the release table, whatever those rows contain ([`res_hydro.f90#L156-L163`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L156-L163)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009's uncontrolled method (`IRESCO = 0`, Eqs. 8:1.1.9–8:1.1.12) released excess above emergency storage immediately and capped principal-spillway release at an average annual rate.
- SWAT+ separates emergency spill (`ab_emer`) from configurable drawdown actions (`days`, `dyrt`, `dyrt1`). See also [Fixed-Rate and Inflow-Based Releases](average-annual-release-rate-for-uncontrolled-reservoir.md), [Broad-Crested Weir Outflow](broad-crested-weir.md), and [Natural Lake Release](natural-lake-release.md).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.1.5.3, Eqs. 8:1.1.9–8:1.1.12, p. 518. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=547)
