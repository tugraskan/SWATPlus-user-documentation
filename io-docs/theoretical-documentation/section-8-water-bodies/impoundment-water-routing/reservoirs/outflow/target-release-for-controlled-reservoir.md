# Target Release for Controlled Reservoir

A controlled reservoir adjusts its release to meet an operating objective such as preserving flood storage, supplying irrigation, or providing water for hydropower. The release is calculated before the final check against available water. Storage used to choose a release includes routed inflow and any withdrawals already made, with direct rain credited later in the daily balance.

A target can be specified as a fraction of principal storage. Inflow supplements the release, while a storage deficit below the target reduces the request before it is floored at zero.

$$
V_{\text{target}} = f_{\text{target}} V_{\text{pr}} \qquad \text{8:1.1.23}
$$

where:

- $V_{\text{target}}$ is target storage ($\text{m}^3$).
- $f_{\text{target}}$ is a dimensionless target multiplier.
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$).

$$
V_{\text{request}} = \max(0,\, V_{\text{in}} + V - V_{\text{target}}) \qquad \text{8:1.1.24}
$$

where:

- $V_{\text{request}}$ is the requested daily release for this action alone ($\text{m}^3$).
- $V_{\text{in}}$ is daily incoming volume ($\text{m}^3$).
- $V$ is current storage including that inflow ($\text{m}^3$).
- $V_{\text{target}}$ is target storage ($\text{m}^3$).

The inflow therefore contributes both to current storage and separately to the release expression.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Target storage | 8:1.1.23 | Direct in `res_hydro` (`case ("inflo_targ")`); reads `lim_const` from condition row `int(const)` |
| Inflow-augmented release | 8:1.1.24 | Direct in `res_hydro` (`case ("inflo_targ")`), without dividing by `nstep` inside the subdaily loop ([`res_hydro.f90#L85-L99`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L85-L99)) |

`case ("inflo_targ")` uses condition row `int(const)` and `pvol_m3` (flooring the running cumulative `ht2%flo` at `0.`):

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L184-L188)

```fortran
              ic = int (d_tbl%act(iac)%const)
              b_lo = pvol_m3 * d_tbl%cond(ic)%lim_const

              ht2%flo = ht2%flo + ht1%flo + (wbody%flo - b_lo)
              ht2%flo = max(0.,ht2%flo)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Target storage $V_{\text{target}}$ | `b_lo` | `pvol_m3 * lim_const` in `case ("inflo_targ")` (m³) |
| Target multiplier $f_{\text{target}}$ | `d_tbl%cond(ic)%lim_const` | [lim_const](../../../../../introduction-1/decision-tables/res_rel.dtl/lim_const.md) on condition row `int(const)` ([const](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md)) |
| Requested release $V_{\text{request}}$ | `ht2%flo` increment | Computed for [`option = "inflo_targ"`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) via [rel](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) (m³) |
| Daily inflow $V_{\text{in}}$ | `ht1%flo` | Routed upstream inflow (`ob(icmd)%hin%flo`, m³) |
| Current storage $V$ | `wbody%flo` | Reservoir storage including inflow minus withdrawals (m³) |
| Principal storage $V_{\text{pr}}$ | `pvol_m3` | [vol_ps](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) (m³) |

### Changes from SWAT 2009

- SWAT 2009's controlled target-release method (`IRESCO = 2`, Eqs. 8:1.1.13–8:1.1.19) set target storage from a monthly input series (`STARG`) or a flood-season rule (`IFLOD1R`, `IFLOD2R`), drew down over `NDTARGR` days, and applied monthly minimum and maximum rates (`OFLOWMN`, `OFLOWMX`).
- SWAT+ replaces that single scheme with configurable decision-table actions: inflow-augmented storage target here, [Hanasaki Irrigation and Non-Irrigation Rules](hanasaki-irrigation-and-non-irrigation-rules.md), [Seasonal Hydropower Release](seasonal-hydropower-release.md), and [Rising and Receding Outflow Lag](outflow-smoothing-lag.md).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.1.5.4, Eqs. 8:1.1.13–8:1.1.19, pp. 519–520. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=548)
