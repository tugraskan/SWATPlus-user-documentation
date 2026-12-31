# Carbonaceous Biological Oxygen Demand

The carbonaceous oxygen demand (CBOD) of the water is the amount of oxygen required to decompose the organic material in the water. CBOD is added to the stream with loadings from surface runoff or point sources. Within the stream, two processes are modeled that impact CBOD levels, both of which serve to reduce the carbonaceous biological oxygen demand as the water moves downstream. The change in CBOD within the stream on a given day is calculated:

$$\Delta \text{cbod} = -(\kappa_1 \cdot \text{cbod} + \kappa_3 \cdot \text{cbod}) \cdot TT \qquad \text{7:3.4.1}$$

where:

- $\Delta \text{cbod}$ is the change in CBOD concentration (mg CBOD/L).
- $\kappa_1$ is the CBOD deoxygenation rate (day⁻¹ or hr⁻¹).
- $\text{cbod}$ is the CBOD concentration (mg CBOD/L).
- $\kappa_3$ is the settling loss rate of CBOD (day⁻¹ or hr⁻¹).
- $TT$ is the flow travel time in the reach segment (day or hr).

Travel time is described under [Flow Rate and Velocity](../water-routing/flow-rate-and-velocity.md).

The user defines the carbonaceous deoxygenation rate at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\kappa_1 = \kappa_{1,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.4.2}$$

where:

- $\kappa_1$ is the CBOD deoxygenation rate (day⁻¹ or hr⁻¹).
- $\kappa_{1,20}$ is the rate at 20 °C (day⁻¹ or hr⁻¹).
- $T_{\text{water}}$ is the average water temperature (°C).

The user defines the settling loss rate of CBOD at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\kappa_3 = \kappa_{3,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.4.3}$$

where:

- $\kappa_3$ is the settling loss rate of CBOD (day⁻¹ or hr⁻¹).
- $\kappa_{3,20}$ is the rate at 20 °C (day⁻¹ or hr⁻¹).
- $T_{\text{water}}$ is the average water temperature (°C).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Change in CBOD | 7:3.4.1 | Transformed. The time-step solver returns the incoming concentration, so neither loss is applied. |
| Deoxygenation rate | 7:3.4.2 | Direct, with no effect on CBOD. |
| Settling rate | 7:3.4.3 | Transformed. The adjusted value is divided by water depth, with no effect on CBOD. |

When inflow is greater than 10⁻⁶ m³/day and flow depth is greater than zero, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L242-L249) sets up both rates and calls the solver:

[ch_watqual4.f90#L242-L249](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L242-L249)

```fortran
        rk1_k = -Theta (ch_nut(jnut)%rk1, thrk1,wtmp)
        rk1_m = wq_k2m (tday, rt_delt, rk1_k, ht3%cbod, ht3%cbod)
        !! calculate corresponding m-term
        rk3_k=0.
        if (rchdep > 0.001)  rk3_k = -Theta (ch_nut(jnut)%rk3, thrk3, wtmp) / rchdep
        factm = rk1_m
        factk = rk3_k
        ht3%cbod = wq_semianalyt (tday, rt_delt, factm, factk, ht3%cbod, ht3%cbod)
```

The travel time passed to the solver is [at most one day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L93-L95), which equals the time step. In that case [wq_k2m.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_k2m.f90#L45-L46) returns zero and [wq_semianalyt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the starting concentration. CBOD therefore leaves the routine with the concentration it came in with.

Just before these lines, the routine takes [the smaller of CBOD and dissolved oxygen](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L240-L241) and does not use the result.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta \text{cbod}$ | Zero | The solver returns its starting value |
| $\text{cbod}$ | `ht3%cbod` | Incoming concentration (mg CBOD/L) |
| $\kappa_1$, $\kappa_{1,20}$ | `rk1_k`, `ch_nut(jnut)%rk1` | [cbn_bod_co](../../../introduction-1/channels/nutrients.cha/cbn_bod_co.md); 1.71 if not positive, then divided by the number of time steps per day |
| $\kappa_3$, $\kappa_{3,20}$ | `rk3_k`, `ch_nut(jnut)%rk3` | [cbn_bod_stl](../../../introduction-1/channels/nutrients.cha/cbn_bod_stl.md), no replacement value, then divided by the number of time steps per day; zero in `rk3_k` when depth is 0.001 m or less |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |
| $TT$ | `tday` | Travel time in days, at most 1 |

### Changes from SWAT 2009

- The intended equations are unchanged.
- The SWAT 2009 input variables are now set in [nutrients.cha](../../../introduction-1/channels/nutrients.cha/README.md):

| SWAT 2009 | SWAT+ column | Default |
| --- | --- | --- |
| RK1 (.swq) | [cbn_bod_co](../../../introduction-1/channels/nutrients.cha/cbn_bod_co.md) | 1.71 |
| RK3 (.swq) | [cbn_bod_stl](../../../introduction-1/channels/nutrients.cha/cbn_bod_stl.md) | 0.36 |

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.4, equations 7:3.4.1–7:3.4.3 and Table 7:3-4, pp. 482–483. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=510)
