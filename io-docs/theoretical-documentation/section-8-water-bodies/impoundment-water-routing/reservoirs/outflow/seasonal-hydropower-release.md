# Seasonal Hydropower Release

In a HYPE-style operating rule, turbine releases vary over an annual cycle. A periodic factor represents seasonal power demand, and a storage factor reduces production release as the reservoir approaches the turbine intake.

A seasonal factor is meant to raise and lower production through the year, following a yearly sinusoidal cycle with a set amplitude and phase (Gharari et al., 2024, Appendix B). The factor is never negative.

Production limits are represented with two storage thresholds set at 20% and 50% of principal capacity.

$$
F_{\text{storage}} = \min\!\left(1, \max\!\left(0, \frac{V - 0.20 V_{\text{pr}}}{0.50 V_{\text{pr}} - 0.20 V_{\text{pr}}}\right)\right) \qquad \text{8:1.1.26}
$$

where:

- $F_{\text{storage}}$ is the dimensionless storage-based production factor.
- $V$ is current storage ($\text{m}^3$).
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$).

$$
V_{\text{power}} = F_{\text{storage}} F_{\text{season}} \bar I\,\Delta t \qquad \text{8:1.1.27}
$$

where:

- $V_{\text{power}}$ is requested daily turbine release ($\text{m}^3$).
- $F_{\text{storage}}$ is the dimensionless storage factor.
- $F_{\text{season}}$ is the dimensionless seasonal demand factor.
- $\bar I$ is long-term mean daily inflow ($\text{m}^3\,\text{d}^{-1}$).
- $\Delta t$ is one day.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Storage factor and turbine release | 8:1.1.26, 8:1.1.27 | Direct in `res_hydro` (`case ("hydrop")`); the seasonal factor it multiplies by differs from the intended cycle, see known implementation issues below |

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

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **The seasonal factor has no sine:** `F_sin = max(0., 1.0 + a_amp * ((2*pi*time%day + b_phase)/365.))`, so the factor changes in a straight line with the day of year and jumps back at the new year ([`res_hydro.f90#L339`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L339)) (from source reading).
* **Releases are multiplied in sub-daily runs:** the full daily release is added on every time step ([`res_hydro.f90#L85-L99`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L85-L99), [`res_hydro.f90#L343`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L343)) (from source reading).
* **Mean inflow starts low:** the 60-month inflow history begins with zeros ([`res_initial.f90#L42-L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L42-L52)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 did not include a seasonal hydropower release rule.
- SWAT+ adds `option = "hydrop"` in `res_rel.dtl` based on the HYPE-style formulation described by Gharari et al. (2024). See also [Target Release for Controlled Reservoir](target-release-for-controlled-reservoir.md), [Hanasaki Irrigation and Non-Irrigation Rules](hanasaki-irrigation-and-non-irrigation-rules.md), and [Rising and Receding Outflow Lag](outflow-smoothing-lag.md).

### Related literature

- Gharari, S., I. Vanderkelen, A. Tefs, N. Mizukami, E. Kluzek, T. Stadnyk, D. Lawrence, and M. P. Clark. (2024). A flexible framework for simulating the water balance of lakes and reservoirs from local to global scales: mizuRoute-Lake. *Water Resources Research*, 60, e2022WR032400. Appendix B describes the hydropower release scheme. [DOI](https://doi.org/10.1029/2022WR032400)
