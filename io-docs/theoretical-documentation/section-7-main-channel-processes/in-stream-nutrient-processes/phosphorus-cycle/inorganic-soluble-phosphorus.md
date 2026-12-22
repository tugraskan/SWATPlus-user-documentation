# Inorganic/Soluble Phosphorus

The amount of soluble, inorganic phosphorus in the stream may be increased by the mineralization of organic phosphorus and diffusion of inorganic phosphorus from the streambed sediments. The soluble phosphorus concentration in the stream may be decreased by the uptake of inorganic P by algae. The change in soluble phosphorus for a given day is:

$$
\Delta \text{solP}_{\text{str}} = \left( \beta_{P,4} \cdot \text{orgP}_{\text{str}} + \frac{\sigma_2}{1000 \cdot \text{depth}} - \alpha_2 \cdot \mu_a \cdot \text{algae} \right) \cdot TT \qquad \text{7:3.3.4}
$$

where:

- $\Delta \text{solP}_{\text{str}}$ is the change in solution phosphorus concentration ($\text{mg P/L}$).
- $\beta_{P,4}$ is the rate constant for mineralization of organic phosphorus ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{orgP}_{\text{str}}$ is the organic phosphorus concentration at the beginning of the day ($\text{mg P/L}$).
- $\sigma_2$ is the benthos (sediment) source rate for soluble P ($\text{mg P}/(\text{m}^2\cdot\text{day})$ or $\text{mg P}/(\text{m}^2\cdot\text{hr})$).
- $\text{depth}$ is the depth of water in the channel ($\text{m}$).
- $\alpha_2$ is the fraction of algal biomass that is phosphorus ($\text{mg P/mg alg}$).
- $\mu_a$ is the local growth rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$).
- $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$).

Equations 7:3.3.2 and 7:3.1.14 calculate $\beta_{P,4}$ and $\mu_a$, and Chapter 7:1 reviews depth and travel time.

The user defines the benthos source rate for soluble P at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$
\sigma_2 = \sigma_{2,20} \cdot 1.074^{(T_{\text{water}} - 20)} \qquad \text{7:3.3.5}
$$

where:

- $\sigma_2$ is the benthos (sediment) source rate for soluble P ($\text{mg P}/(\text{m}^2\cdot\text{day})$ or $\text{mg P}/(\text{m}^2\cdot\text{hr})$).
- $\sigma_{2,20}$ is the benthos source rate at $20\,^\circ\text{C}$.
- $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.3.4 Soluble phosphorus balance | $\Delta \text{solP}_{\text{str}} = \left( \beta_{P,4} \cdot \text{orgP}_{\text{str}} + \frac{\sigma_2}{1000 \cdot \text{depth}} - \alpha_2 \cdot \mu_a \cdot \text{algae} \right) \cdot TT$ | **Modified**. The benthic term uses the bankfull depth and lacks the factor of 1,000 (suspected bug). A result below $10^{-6}$ mg/L becomes zero. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L325-L329) |
| 7:3.3.5 Benthic source rate | $\sigma_2 = \sigma_{2,20} \cdot 1.074^{(T_{\text{water}} - 20)}$ | **Direct**. Evaluated inside the balance. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L326) |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) applies the balance over the travel time in one step:

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L321-L329)

```fortran
        !! calculate dissolved phosphorus concentration at end of day QUAL2E section 3.4.2 equation III-25
        factk = 0.
        factm = -bc4_m + ch_nut(jnut)%ai2 * alg_m
        !ht3%solp = wq_semianalyt (tday, rt_delt, factm, 0., ht5%solp, dispin)
        xx = Theta (ch_nut(jnut)%bc4, thbc4,wtmp) * ht3%sedp
        yy = Theta(ch_nut(jnut)%rs2, thrs2, wtmp) / (sd_chd(jrch)%chd)
        zz = ch_nut(jnut)%ai2 * Theta(gra,thgra,wtmp) * algin
        ht3%solp = ht3%solp + (xx + yy - zz) * tday
        if (ht3%solp < 1.e-6) ht3%solp = 0.
```

The benthic term `yy = Theta(ch_nut(jnut)%rs2, thrs2, wtmp) / (sd_chd(jrch)%chd)` uses bankfull channel depth `sd_chd(jrch)%chd` rather than instantaneous flow depth `rchdep` (`sd_chd(jrch)` is also indexed by reach index `jrch`), and omits the `1000.` denominator factor (`L/m^3`) in Equation 7:3.3.4—producing benthic soluble P concentration gains `1000` times larger per unit depth than Equation 7:3.3.4 specifies. `ht3%solp` is the only kinetic transformation actively modifying concentration inside `ch_watqual4` (unless overwritten by `bsn_cc%qual2e == 1`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Benthic source $\sigma_{2,20}$ ($\text{mg P}/(\text{m}^2\cdot\text{day})$) | `ch_nut(jnut)%rs2` | [ben\_disp](../../../../introduction-1/channels/nutrients.cha/ben_disp.md); 0.05 when the entry is zero or negative |
| Phosphorus fraction $\alpha_2$ | `ch_nut(jnut)%ai2` | [alg\_p](../../../../introduction-1/channels/nutrients.cha/alg_p.md); 0.015 when the entry is zero or negative |
| Mineralization rate $\beta_{P,4}$ (1/day) | `Theta(ch_nut(jnut)%bc4, thbc4, wtmp)` | [Organic Phosphorus](organic-phosphorus.md) |
| Benthic source $\sigma_2$ | `Theta(ch_nut(jnut)%rs2, thrs2, wtmp)` | Calculated |
| Growth rate $\mu_a$ (1/day) | `Theta(gra, thgra, wtmp)` | [Local Specific Growth Rate of Algae](../algae/algal-growth/local-specific-growth-rate-of-algae.md) |
| Algal biomass $\text{algae}$ (mg/L) | `algin` | Incoming biomass |
| Organic phosphorus $\text{orgP}_{\text{str}}$ (mg/L) | `ht3%sedp` | Incoming concentration |
| Change $\Delta\text{solP}_{\text{str}}$ (mg/L) | `(xx + yy - zz) * tday` | Calculated |
| Depth $\text{depth}$ (m) | `sd_chd(jrch)%chd` | Bankfull depth |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |
| Water temperature $T_{\text{water}}$ (°C) | `wtmp` | Air-temperature regression, at least 0.1 °C |

### Changes from SWAT 2009

SWAT+ keeps the SWAT 2009 balance and its single step over the travel time (equation 7:3.3.4). The benthic release term changed in the code, as described above. A basin option replaces the result with the [simplified exchange](../README.md).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.3.2, Eq. 7:3.3.4–7:3.3.5 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
