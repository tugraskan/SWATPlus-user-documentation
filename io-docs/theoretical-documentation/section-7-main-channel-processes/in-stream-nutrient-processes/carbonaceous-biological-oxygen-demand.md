# Carbonaceous Biological Oxygen Demand

The carbonaceous oxygen demand (CBOD) of the water is the amount of oxygen required to decompose the organic material in the water. CBOD is added to the stream with loadings from surface runoff or point sources. Within the stream, two processes are modeled that impact CBOD levels, both of which serve to reduce the carbonaceous biological oxygen demand as the water moves downstream. The change in CBOD within the stream on a given day is calculated:

$$
\Delta \text{cbod} = -(\kappa_1 \cdot \text{cbod} + \kappa_3 \cdot \text{cbod}) \cdot TT \qquad \text{7:3.4.1}
$$

where:

- $\Delta \text{cbod}$ is the change in carbonaceous biological oxygen demand concentration ($\text{mg CBOD/L}$).
- $\kappa_1$ is the CBOD deoxygenation rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{cbod}$ is the carbonaceous biological oxygen demand concentration ($\text{mg CBOD/L}$).
- $\kappa_3$ is the settling loss rate of CBOD ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$).

The calculation of travel time is reviewed in Chapter 7:1.

The user defines the carbonaceous deoxygenation rate at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$
\kappa_1 = \kappa_{1,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.4.2}
$$

where:

- $\kappa_1$ is the CBOD deoxygenation rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\kappa_{1,20}$ is the CBOD deoxygenation rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

The user defines the settling loss rate of CBOD at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$
\kappa_3 = \kappa_{3,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.4.3}
$$

where:

- $\kappa_3$ is the settling loss rate of CBOD ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\kappa_{3,20}$ is the settling loss rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.4.1 Oxygen demand balance | $\Delta \text{cbod} = -(\kappa_1 \cdot \text{cbod} + \kappa_3 \cdot \text{cbod}) \cdot TT$ | **Modified**. The solver returns the incoming concentration in every step, so the balance has no effect. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L247-L249) |
| 7:3.4.2 Deoxygenation rate | $\kappa_1 = \kappa_{1,20} \cdot 1.047^{(T_{\text{water}} - 20)}$ | **Direct**. The rate has no effect on the result. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L242-L243) |
| 7:3.4.3 Settling loss rate | $\kappa_3 = \kappa_{3,20} \cdot 1.024^{(T_{\text{water}} - 20)}$ | **Modified**. The adjusted rate is divided by depth. It has no effect on the result. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L245-L246) |

In [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90), `cbodo` and `cbodoin` are computed as `min(ht3%cbod, ht3%dox)` but unused, `rk1_m` is evaluated from `wq_k2m`, `rk3_k` is divided by `rchdep` (`rchdep > 0.001`), and `wq_semianalyt` updates `ht3%cbod` (returning `ht3%cbod` unchanged when `tday <= rt_delt`):

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L240-L249)

```fortran
        cbodo = min (ht3%cbod, ht3%dox)
        cbodoin = min (ht3%cbod, ht3%dox)
        rk1_k = -Theta (ch_nut(jnut)%rk1, thrk1,wtmp)
        rk1_m = wq_k2m (tday, rt_delt, rk1_k, ht3%cbod, ht3%cbod)
        !! calculate corresponding m-term
        rk3_k=0.
        if (rchdep > 0.001)  rk3_k = -Theta (ch_nut(jnut)%rk3, thrk3, wtmp) / rchdep
        factm = rk1_m
        factk = rk3_k
        ht3%cbod = wq_semianalyt (tday, rt_delt, factm, factk, ht3%cbod, ht3%cbod)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Deoxygenation rate $\kappa_{1,20}$ (1/day) | `ch_nut(jnut)%rk1` | [cbn\_bod\_co](../../../introduction-1/channels/nutrients.cha/cbn_bod_co.md); 1.71 when the entry is zero or negative |
| Settling loss rate $\kappa_{3,20}$ (1/day) | `ch_nut(jnut)%rk3` | [cbn\_bod\_stl](../../../introduction-1/channels/nutrients.cha/cbn_bod_stl.md) |
| Adjusted rates $\kappa_1$, $\kappa_3$ (1/day) | `rk1_k`, `rk3_k` | Stored as negative values; `rk3_k` is divided by depth |
| Oxygen demand $\text{cbod}$ and its change $\Delta\text{cbod}$ (mg/L) | `ht3%cbod` | Incoming concentration; the change is zero |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |
| Water temperature $T_{\text{water}}$ (°C) | `wtmp` | Air-temperature regression, at least 0.1 °C |

### Changes from SWAT 2009

SWAT 2009 applied both losses over the travel time. SWAT+ divides the settling loss rate by depth, and its solver returns the incoming concentration.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.4, Eq. 7:3.4.1–7:3.4.3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
