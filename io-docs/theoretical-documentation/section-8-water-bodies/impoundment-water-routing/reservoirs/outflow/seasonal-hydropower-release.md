# Seasonal Hydropower Release

In a HYPE-style operating rule, turbine releases vary over an annual cycle. A periodic factor represents seasonal power demand, and a storage factor reduces production release as the reservoir approaches the turbine intake. A conceptual seasonal factor following Gharari et al. (2024, Appendix B) is:

$$
F_{\text{season}} = \max\!\left(0,\, 1 + A\sin\!\left(\frac{2\pi d + B}{365}\right)\right) \qquad \text{8:1.1.31}
$$

where:

- $F_{\text{season}}$ is the dimensionless seasonal demand factor.
- $A$ is the dimensionless amplitude.
- $d$ is the day-of-year number.
- $B$ is the phase offset in the numerator, with $B/365$ giving the angular shift in radians.
- $365$ is the reference number of days in the annual cycle.

Production limits are represented with two storage thresholds set at 20% and 50% of principal capacity.

$$
F_{\text{storage}} = \min\!\left(1, \max\!\left(0, \frac{V - 0.20 V_{\text{pr}}}{0.50 V_{\text{pr}} - 0.20 V_{\text{pr}}}\right)\right) \qquad \text{8:1.1.32}
$$

where:

- $F_{\text{storage}}$ is the dimensionless storage-based production factor.
- $V$ is current storage ($\text{m}^3$).
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$).

$$
V_{\text{power}} = F_{\text{storage}} F_{\text{season}} \bar I\,\Delta t \qquad \text{8:1.1.33}
$$

where:

- $V_{\text{power}}$ is requested daily turbine release ($\text{m}^3$).
- $F_{\text{storage}}$ is the dimensionless storage factor.
- $F_{\text{season}}$ is the dimensionless seasonal factor.
- $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).
- $\Delta t$ is one day.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Seasonal factor | 8:1.1.31 | Transformed in `res_hydro` (`case ("hydrop")`): omits the `sin()` call, growing linearly with day of year before flooring at zero |
| Storage factor and turbine release | 8:1.1.32, 8:1.1.33 | Direct in `res_hydro` (`case ("hydrop")`), without dividing by `nstep` inside the subdaily loop ([`res_hydro.f90#L85-L99`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L85-L99)) |

The active SWAT+ seasonal factor omits the sine function:

$$
F_{\text{season}} = \max\!\left(0,\, 1 + A\frac{2\pi d + B}{365}\right)
$$

where:

- $F_{\text{season}}$ is the active dimensionless seasonal factor.
- $A$ is `a_amp` from `const`.
- $d$ is the day-of-year number (`time%day`).
- $B$ is `b_phase` from `const2`.

The `case ("hydrop")` block evaluates the storage and seasonal factors and adds their product times `I_mean` to `ht2%flo`:

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L332-L343)

```fortran
                a_amp       = dtbl_res(id)%act(iac)%const
                b_phase     = dtbl_res(id)%act(iac)%const2
                s_min_hype  = 0.20 * pvol_m3
                s_lim_hype  = 0.50 * pvol_m3
                res_ob(jres)%I_mean  = sum(res_ob(jres)%I_mon_past)/size(res_ob(jres)%I_mon_past)           ! Long term mean inflow from rolling window (m3/day)

                F_lin  = min(1.,max(0.,(vol-s_min_hype)/(s_lim_hype-s_min_hype)))                           ! Linear factor based on storage limitations for energy
                F_sin  = max(0.,1.0 + a_amp *((2*pi*time%day + b_phase)/(365.)))                            ! Sinusoidal factor based on demand per day of the year

                target_rel =  res_ob(jres)%I_mean

                ht2%flo = ht2%flo + F_lin*F_sin*target_rel
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Amplitude $A$ | `a_amp` | [const](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) ([`option = "hydrop"`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) via [rel](../../../../../introduction-1/reservoirs/reservoir.res/rel.md)) |
| Phase offset $B$ | `b_phase` | [const2](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) |
| Day of year $d$ | `time%day` | Simulation day of year (`365.` d cycle) |
| Current storage $V$ | `vol` | Reservoir storage in `res_hydro` (m³) |
| Principal storage $V_{\text{pr}}$ | `pvol_m3` | [vol_ps](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) (m³; `0.20` and `0.50` thresholds) |
| Storage & seasonal factors $F_{\text{storage}}, F_{\text{season}}$ | `F_lin`, `F_sin` | Computed in `case ("hydrop")` (dimensionless) |
| Long-term mean inflow $\bar I$ | `res_ob(jres)%I_mean` | Mean of 60-month `I_mon_past` ($\text{m}^3/\text{d}$) |
| Requested turbine release $V_{\text{power}}$ | `ht2%flo` increment | `F_lin * F_sin * target_rel` (m³; implicit daily $\Delta t$) |

### Changes from SWAT 2009

- SWAT 2009 did not include a seasonal hydropower release rule.
- SWAT+ adds `option = "hydrop"` in `res_rel.dtl` based on the HYPE-style formulation described by Gharari et al. (2024). See also [Target Release for Controlled Reservoir](target-release-for-controlled-reservoir.md), [Hanasaki Irrigation and Non-Irrigation Rules](hanasaki-irrigation-and-non-irrigation-rules.md), and [Rising and Receding Outflow Lag](outflow-smoothing-lag.md).

### Related literature

- Gharari, S., I. Vanderkelen, A. Tefs, N. Mizukami, E. Kluzek, T. Stadnyk, D. Lawrence, and M. P. Clark. (2024). A flexible framework for simulating the water balance of lakes and reservoirs from local to global scales: mizuRoute-Lake. *Water Resources Research*, 60, e2022WR032400. Appendix B describes the hydropower release scheme. [DOI](https://doi.org/10.1029/2022WR032400)
