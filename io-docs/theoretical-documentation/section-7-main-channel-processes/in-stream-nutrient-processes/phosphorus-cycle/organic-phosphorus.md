# Organic Phosphorus

The amount of organic phosphorus in the stream may be increased by the conversion of algal biomass phosphorus to organic phosphorus. Organic phosphorus concentration in the stream may be decreased by the conversion of organic phosphorus to soluble inorganic phosphorus or the settling of organic phosphorus with sediment. The change in organic phosphorus for a given day is:

$$
\Delta \text{orgP}_{\text{str}} = \left( \alpha_2 \cdot \rho_a \cdot \text{algae} - \beta_{P,4} \cdot \text{orgP}_{\text{str}} - \sigma_5 \cdot \text{orgP}_{\text{str}} \right) \cdot TT \qquad \text{7:3.3.1}
$$

where:

- $\Delta \text{orgP}_{\text{str}}$ is the change in organic phosphorus concentration ($\text{mg P/L}$).
- $\alpha_2$ is the user-defined fraction of algal biomass that is phosphorus ($\text{mg P/mg alg}$).
- $\rho_a$ is the local respiration or death rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$).
- $\beta_{P,4}$ is the rate constant for mineralization of organic phosphorus ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{orgP}_{\text{str}}$ is the organic phosphorus concentration at the beginning of the day ($\text{mg P/L}$).
- $\sigma_5$ is the rate coefficient for organic phosphorus settling ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$).

Equation 7:3.1.15 describes the calculation of the local respiration rate of algae. Chapter 7:1 reviews travel time.

The user defines the local rate constant for mineralization of organic phosphorus at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$
\beta_{P,4} = \beta_{P,4,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.3.2}
$$

where:

- $\beta_{P,4}$ is the rate constant for mineralization of organic phosphorus ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\beta_{P,4,20}$ is the rate constant at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

The user defines the rate coefficient for organic phosphorus settling at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$
\sigma_5 = \sigma_{5,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.3.3}
$$

where:

- $\sigma_5$ is the rate coefficient for organic phosphorus settling ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\sigma_{5,20}$ is the settling rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.3.1 Organic phosphorus balance | $\Delta \text{orgP}_{\text{str}} = \left( \alpha_2 \cdot \rho_a \cdot \text{algae} - \beta_{P,4} \cdot \text{orgP}_{\text{str}} - \sigma_5 \cdot \text{orgP}_{\text{str}} \right) \cdot TT$ | **Modified**. The algal source is omitted. The solver returns the incoming concentration in every step, so the balance has no effect. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L310-L314) |
| 7:3.3.2 Mineralization rate | $\beta_{P,4} = \beta_{P,4,20} \cdot 1.047^{(T_{\text{water}} - 20)}$ | **Direct**. Also supplies the soluble phosphorus balance. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L305-L306) |
| 7:3.3.3 Settling rate | $\sigma_5 = \sigma_{5,20} \cdot 1.024^{(T_{\text{water}} - 20)}$ | **Modified**. The adjusted rate is divided by depth. It has no effect on the result. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L307-L308) |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates temperature-adjusted `bc4_k` and `rs5_k` (divided by `rchdep` when `rchdep > 0.001` m), passes `factm = bc4_m` (without algal respiration organic P gain) and `factk = -rs5_k` to `wq_semianalyt`, and exits with `ht3%sedp` unchanged whenever `tday <= rt_delt` (or `ht3%sedp = 0.` if `< 1.e-6`):

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L305-L314)

```fortran
        bc4_k = Theta (ch_nut(jnut)%bc4, thbc4,wtmp)
        bc4_m = wq_k2m (tday, rt_delt, -bc4_k, ht3%sedp, ht3%sedp)
        rs5_k = 0.
        if (rchdep > 0.001) rs5_k = Theta (ch_nut(jnut)%rs5, thrs5, wtmp) / rchdep

        factk = -rs5_k
        factm = bc4_m

        ht3%sedp = wq_semianalyt (tday, rt_delt, factm, factk, ht3%sedp, ht3%sedp)
        if (ht3%sedp < 1.e-6) ht3%sedp = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Phosphorus fraction $\alpha_2$ | `ch_nut(jnut)%ai2` | [alg\_p](../../../../introduction-1/channels/nutrients.cha/alg_p.md); 0.015 when the entry is zero or negative. Not used in this balance |
| Mineralization rate $\beta_{P,4,20}$ (1/day) | `ch_nut(jnut)%bc4` | [ptlp\_solp](../../../../introduction-1/channels/nutrients.cha/ptlp_solp.md); 0.35 when the entry is zero or negative |
| Settling rate $\sigma_{5,20}$ (1/day) | `ch_nut(jnut)%rs5` | [ptlp\_stl](../../../../introduction-1/channels/nutrients.cha/ptlp_stl.md); 0.05 when the entry is zero or negative |
| Adjusted rates $\beta_{P,4}$, $\sigma_5$ (1/day) | `bc4_k`, `rs5_k` | `rs5_k` is divided by depth |
| Respiration rate $\rho_a$, algal biomass $\text{algae}$ | Not used in this balance | The algal source is omitted |
| Organic phosphorus $\text{orgP}_{\text{str}}$ and its change $\Delta\text{orgP}_{\text{str}}$ (mg/L) | `ht3%sedp` | Incoming concentration; the change is zero |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |
| Water temperature $T_{\text{water}}$ (°C) | `wtmp` | Air-temperature regression, at least 0.1 °C |

### Changes from SWAT 2009

SWAT 2009 added phosphorus from algal respiration and applied the rates over the travel time. SWAT+ omits the algal source and divides the settling rate by depth. Its solver returns the incoming concentration, so organic phosphorus is not reduced by the amount mineralized to soluble phosphorus.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.3.1, Eq. 7:3.3.1–7:3.3.3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
