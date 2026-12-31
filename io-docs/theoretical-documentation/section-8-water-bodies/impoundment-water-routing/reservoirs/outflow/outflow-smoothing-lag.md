# Rising and Receding Outflow Lag

Reservoir release can change abruptly when an operating threshold is crossed. Exponential smoothing blends the new daily release request with the carried smoothed release from the prior day. Separate rising and receding weights let increases and decreases respond at different rates.

$$
V_t^{\text{smooth}} =
\begin{cases}
e^{-L_{\uparrow}} V_t^{\text{raw}} + (1 - e^{-L_{\uparrow}}) V_{t-1}^{\text{smooth}}, &
V_t^{\text{raw}} > V_{t-1}^{\text{smooth}}\\
e^{-L_{\downarrow}} V_t^{\text{raw}} + (1 - e^{-L_{\downarrow}}) V_{t-1}^{\text{smooth}}, &
V_t^{\text{raw}} \le V_{t-1}^{\text{smooth}}
\end{cases} \qquad \text{8:1.1.34}
$$

where:

- $t$ is the daily time index.
- $V_t^{\text{smooth}}$ is today's smoothed release request before the storage cap ($\text{m}^3$).
- $V_t^{\text{raw}}$ is today's unsmoothed release request ($\text{m}^3$).
- $V_{t-1}^{\text{smooth}}$ is the previous day's smoothed release request before its storage cap ($\text{m}^3$).
- $L_{\uparrow}$ and $L_{\downarrow}$ are dimensionless rising and receding lag parameters. A zero lag passes the new request through, while a positive lag gives weight to the carried request.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Rising and receding outflow lag | 8:1.1.34 | Direct in `res_control` on the decision-table path (`rel_tbl == "d"`), with sub-`1.e-15` flush to zero and `prev_flo` saved before the storage cap |

[`res_initial.f90#L57-L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L57-L59) loads `lag_up` and `lag_down` from the repurposed shape-coefficient columns. Each day, `res_control` flushes sub-`1.e-15` values to zero, blends using `exp(-lag)`, and saves `prev_flo` before the storage cap ([`res_control.f90#L177-L185`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L185)):

[res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L147-L159)

```fortran
          alpha_up = Exp(-res_ob(jres)%lag_up)
          alpha_down = Exp(-res_ob(jres)%lag_down)
          !! lag outflow when flows are receding
          !! flush denormal outflow AND carried prev_flo to 0 before the lag multiplies
          !! (both x*alpha terms underflow the FPE trap when a value has decayed to ~1e-40)
          if (abs(ht2%flo) < 1.e-15) ht2%flo = 0.
          if (abs(res_ob(jres)%prev_flo) < 1.e-15) res_ob(jres)%prev_flo = 0.
          if (res_ob(jres)%prev_flo < ht2%flo) then
            ht2%flo = ht2%flo * alpha_up + res_ob(jres)%prev_flo * (1. - alpha_up)
          else
            ht2%flo = ht2%flo * alpha_down + res_ob(jres)%prev_flo * (1. - alpha_down)
          end if
          res_ob(jres)%prev_flo = ht2%flo
```

This smoothing runs only on the decision-table path (`rel_tbl == "d"`); the alternate `ctbl_` condition-table path bypasses it ([Outflow](README.md)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Raw release request $V_t^{\text{raw}}$ | `ht2%flo` before lag | Accumulated release request from `res_hydro` (m³) |
| Smoothed release request $V_t^{\text{smooth}}$ | `ht2%flo` after lag | Blended request prior to the storage cap (m³) |
| Prior smoothed request $V_{t-1}^{\text{smooth}}$ | `res_ob(jres)%prev_flo` | Saved before storage cap on the previous day (m³) |
| Rising lag $L_{\uparrow}$ | `res_ob(jres)%lag_up` | [shp_co1](../../../../../introduction-1/reservoirs/hydrology.res/shp_co1.md) (dimensionless) |
| Receding lag $L_{\downarrow}$ | `res_ob(jres)%lag_down` | [shp_co2](../../../../../introduction-1/reservoirs/hydrology.res/sho_co2.md) (dimensionless) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Day-of-year conditions in condition tables never see the actual day:** `res_rel_conds` compares the variable `day` ([`res_rel_conds.f90#L33-L34`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_rel_conds.f90#L33-L34)), which is set to zero where it is declared ([`reservoir_conditions_module.f90#L8`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_conditions_module.f90#L8)) and never updated (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 did not apply rising and receding exponential smoothing to reservoir releases.
- SWAT+ reuses the two shape-coefficient columns of hydrology.res as the lag parameters for decision-table releases. See also [Target Release for Controlled Reservoir](target-release-for-controlled-reservoir.md), [Hanasaki Irrigation and Non-Irrigation Rules](hanasaki-irrigation-and-non-irrigation-rules.md), and [Seasonal Hydropower Release](seasonal-hydropower-release.md).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.1.5, p. 517. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=546)
