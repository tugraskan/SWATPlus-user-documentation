# Hanasaki Irrigation and Non-Irrigation Rules

Hanasaki et al. (2006) calculate a provisional monthly release from the reservoir's operating purpose, then adjust it for storage and recent inflow. The capacity ratio measures how much of a typical year's inflow the reservoir can hold.

$$
c = \frac{\max(V_{\text{pr}}, V_{\text{em}})}{T_y \bar I} \qquad \text{8:1.1.25}
$$

where:

- $c$ is the dimensionless capacity ratio.
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$).
- $V_{\text{em}}$ is emergency spillway storage ($\text{m}^3$).
- $T_y = 365.25\,\text{d}$ is the reference year length.
- $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).

A storage coefficient reduces releases following low starting storage and increases them when starting storage is high.

$$
k_r = \frac{S_{\text{start}}}{a \max(V_{\text{pr}}, V_{\text{em}})} \qquad \text{8:1.1.26}
$$

where:

- $k_r$ is the dimensionless fill-based release coefficient.
- $S_{\text{start}}$ is reference starting storage ($\text{m}^3$).
- $a$ is the dimensionless reference fill fraction.
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$).
- $V_{\text{em}}$ is emergency spillway storage ($\text{m}^3$).

For non-irrigation reservoirs, the provisional mean daily rate for the month is the long-term mean inflow.

$$
R_{\text{nonirr},m}^{(0)} = \bar I \qquad \text{8:1.1.27}
$$

where:

- $R_{\text{nonirr},m}^{(0)}$ is the provisional mean daily release rate for month $m$ ($\text{m}^3\,\text{d}^{-1}$).
- $m$ is the monthly period used by the operating rule.
- $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).

For irrigation reservoirs, the rule compares long-term mean demand with a threshold share of long-term mean inflow. When demand is high, the provisional release follows the ratio of monthly to average demand. When demand is low, the monthly demand departure is added to the mean inflow.

$$
R_{\text{irr},m}^{(0)} = \bar I + D_m - \bar D \qquad (\bar D < \beta \bar I) \qquad \text{8:1.1.28}
$$

where:

- $R_{\text{irr},m}^{(0)}$ is the provisional mean daily irrigation release rate ($\text{m}^3\,\text{d}^{-1}$).
- $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).
- $D_m$ is mean daily demand for the monthly period ($\text{m}^3\,\text{d}^{-1}$).
- $\bar D$ is long-term mean daily demand ($\text{m}^3\,\text{d}^{-1}$).
- $\beta$ is the demand threshold (dimensionless).

For both operating purposes, larger reservoirs can sustain a release based mainly on stored water and the planned target, while smaller reservoirs give more weight to recent inflow. At a capacity ratio of one half the two expressions meet.

$$
R_{j,m} =
\begin{cases}
k_r R_{j,m}^{(0)}, & c \ge 0.5\\
(2c)^2 k_r R_{j,m}^{(0)} + [1 - (2c)^2] I_m, & 0 \le c < 0.5
\end{cases} \qquad \text{8:1.1.29}
$$

where:

- $R_{j,m}$ is the adjusted monthly mean daily release rate for operating purpose $j$ ($\text{m}^3\,\text{d}^{-1}$), before smoothing or a water-availability limit.
- $R_{j,m}^{(0)}$ is the provisional rate for operating purpose $j$ ($\text{m}^3\,\text{d}^{-1}$).
- $j$ denotes irrigation or non-irrigation, and $m$ denotes the monthly period.
- $k_r$ is the dimensionless fill-based coefficient.
- $I_m$ is the most recent stored monthly mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).
- $c$ is the dimensionless capacity ratio.

Because the release is expressed as a daily rate, one day's release volume has the same numerical value.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Non-irrigation rule (`nonirr-h06`) | 8:1.1.25–8:1.1.27, 8:1.1.29 | Direct in `res_hydro`; see known implementation issues below |
| Irrigation rule (`irr-h06`) | 8:1.1.25, 8:1.1.26, 8:1.1.28, 8:1.1.29 | Direct for low demand, using the `beta * I_mean` threshold; see known implementation issues below |

[`res_initial.f90#L37-L55`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L37-L55) initializes `S_ini` to `max(pvol, evol)` and zeroes the 60-month rolling history arrays. [`res_control.f90#L71-L124`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L71-L124) updates the rolling histories at month end before release calculation. For `nonirr-h06`, after refreshing `S_ini` on day 1 of the month ([`res_hydro.f90#L253-L275`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L253-L275)), the fill coefficient and release are computed as:

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L277-L287)

```fortran
                er = res_ob(jres)%S_ini/(alpha*smax)

                !! Define release target
                target_rel =  res_ob(jres)%I_mean

                !! Calculate release
                if (res_ob(jres)%c_ratio >= 0.5) then
                    ht2%flo = ht2%flo + er * target_rel
                else
                    ht2%flo = er*target_rel*(2*res_ob(jres)%c_ratio)**2 + (1-(2*res_ob(jres)%c_ratio)**2)*I_mon
                end if
```

For `irr-h06`, after refreshing `S_ini` ([`res_hydro.f90#L289-L310`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L289-L310)), the provisional release is computed by demand branch and then adjusted:

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L312-L328)

```fortran
                er = res_ob(jres)%S_ini/(alpha*smax)

                !! Determine release target (Condition depends on wether the irrigation demand surpassess environmental flow requirements)
                if (res_ob(jres)%d_mean >= beta*res_ob(jres)%I_mean) then
                    target_rel = 0.10*res_ob(jres)%I_mean + 0.9*(d_mon/res_ob(jres)%d_mean)

                else
                    target_rel = res_ob(jres)%I_mean + d_mon - res_ob(jres)%d_mean

                end if

                !! Calculate release
                if (res_ob(jres)%c_ratio >= 0.5) then
                    ht2%flo = ht2%flo + er * target_rel
                else
                    ht2%flo = er*target_rel*(2*res_ob(jres)%c_ratio)**2 + (1-(2*res_ob(jres)%c_ratio)**2)*I_mon
                end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Capacity ratio $c$, reference year $T_y$ | `res_ob(jres)%c_ratio`, `365.25` | `smax / (I_mean * 365.25)` |
| Principal and emergency capacity $V_{\text{pr}}, V_{\text{em}}$ | `pvol_m3`, `evol_m3` | [vol_ps](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) and [vol_es](../../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) (m³; `smax = max(pvol_m3, evol_m3)`) |
| Long-term & monthly inflow $\bar I, I_m$ | `res_ob(jres)%I_mean`, `I_mon` | 60-month mean and latest entry in `I_mon_past` ($\text{m}^3/\text{d}$) |
| Long-term & monthly demand $\bar D, D_m$ | `res_ob(jres)%d_mean`, `d_mon` | 60-month mean and latest entry in `d_mon_past` ($\text{m}^3/\text{d}$) |
| Release coefficient $k_r$, start storage $S_{\text{start}}$, fill factor $a$ | `er`, `res_ob(jres)%S_ini`, `alpha` | `S_ini / (alpha * smax)` using [const](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) (`nonirr-h06`, `irr-h06`) |
| Provisional & adjusted rates $R_{\text{nonirr},m}^{(0)}, R_{\text{irr},m}^{(0)}, R_{j,m}$ | `target_rel`, `ht2%flo` | Computed per [option](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) via [rel](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) |
| Demand threshold $\beta$ | `beta` | [const2](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) (`irr-h06`) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (5)</summary>

* **High-demand irrigation release is mis-scaled:** when `d_mean >= beta * I_mean`, `target_rel = 0.10*I_mean + 0.9*(d_mon/d_mean)`, so the demand ratio is not multiplied by the mean inflow ([`res_hydro.f90#L315-L316`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L315-L316)) (from source reading).
* **Small reservoirs replace other releases:** when `c_ratio < 0.5`, the rule assigns `ht2%flo` and discards releases from earlier actions ([`res_hydro.f90#L285-L286`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L285-L286), [`res_hydro.f90#L327-L328`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L327-L328)) (from source reading).
* **Releases are multiplied in sub-daily runs:** when `c_ratio >= 0.5`, the full daily release is added on every time step ([`res_hydro.f90#L282-L283`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L282-L283), [`res_hydro.f90#L324-L325`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L324-L325)) (from source reading).
* **The history starts at zero:** averages include zeros until 60 months have passed ([`res_initial.f90#L42-L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L42-L52)), and divisions by the mean inflow or mean demand are not guarded ([`res_hydro.f90#L299-L316`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L299-L316)) (from source reading).
* **All reservoirs share one demand tracker:** `irrig_track_b` is declared once with a saved value, so reservoirs can affect each other ([`res_control.f90#L37`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L37), [`res_control.f90#L71-L76`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L71-L76)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 did not include the Hanasaki et al. (2006) irrigation and non-irrigation reservoir rules.
- SWAT+ adds `nonirr-h06` and `irr-h06` as `res_rel.dtl` actions driven by 60-month rolling inflow and demand histories. See also [Target Release for Controlled Reservoir](target-release-for-controlled-reservoir.md), [Seasonal Hydropower Release](seasonal-hydropower-release.md), and [Rising and Receding Outflow Lag](outflow-smoothing-lag.md).

### Related literature

- Hanasaki, N., S. Kanae, and T. Oki. (2006). A reservoir operation scheme for global river routing models. *Journal of Hydrology*, 327(1–2), 22–41. Equations 3–7 give the storage, demand, and capacity relations. [DOI](https://doi.org/10.1016/j.jhydrol.2005.11.011)
- Gharari, S., I. Vanderkelen, A. Tefs, N. Mizukami, E. Kluzek, T. Stadnyk, D. Lawrence, and M. P. Clark. (2024). A flexible framework for simulating the water balance of lakes and reservoirs from local to global scales: mizuRoute-Lake. *Water Resources Research*, 60, e2022WR032400. Appendix C describes the rolling-memory release scheme. [DOI](https://doi.org/10.1029/2022WR032400)
