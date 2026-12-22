# Nitrate

The amount of nitrate ($\text{NO}_{3}^-$) in the stream may be increased by the oxidation of $\text{NO}_{2}^-$. The nitrate concentration in the stream may be decreased by the uptake of $\text{NO}_{3}^-$ by algae. The change in nitrate for a given day is:

$$
\Delta \text{NO3}_{\text{str}} = \left( \beta_{N,2} \cdot \text{NO2}_{\text{str}} - (1 - fr_{\text{NH4}}) \cdot \alpha_1 \cdot \mu_a \cdot \text{algae} \right) \cdot TT \qquad \text{7:3.2.10}
$$

where:

- $\Delta \text{NO3}_{\text{str}}$ is the change in nitrate concentration ($\text{mg N/L}$).
- $\beta_{N,2}$ is the rate constant for biological oxidation of nitrite to nitrate ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{NO2}_{\text{str}}$ is the nitrite concentration at the beginning of the day ($\text{mg N/L}$).
- $fr_{\text{NH4}}$ is the fraction of algal nitrogen uptake from the ammonium pool.
- $\alpha_1$ is the fraction of algal biomass that is nitrogen ($\text{mg N/mg alg}$).
- $\mu_a$ is the local growth rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$).
- $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$).

Equations 7:3.2.9, 7:3.2.7, and 7:3.1.14 calculate $\beta_{N,2}$, $fr_{\text{NH4}}$, and $\mu_a$, respectively. Chapter 7:1 reviews travel time.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.2.10 Nitrate balance | $\Delta \text{NO3}_{\text{str}} = \left( \beta_{N,2} \cdot \text{NO2}_{\text{str}} - (1 - fr_{\text{NH4}}) \cdot \alpha_1 \cdot \mu_a \cdot \text{algae} \right) \cdot TT$ | **Modified**. Algal uptake is computed but not applied. The solver returns the incoming concentration in every step, so the balance has no effect. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L220) [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L296-L300) |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates algal nitrate uptake `alg_no3_m`, which is never added to `factm` (`-bc2_m`) in [ch_watqual4](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90):

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L220)

```fortran
        alg_no3_m = -alg_m * (1. - f1) * ch_nut(jnut)%ai1
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L296-L300)

```fortran
        factk = 0.
        factm = -bc2_m

        ht3%no3 = wq_semianalyt (tday, rt_delt, factm, 0., ht3%no3, ht3%no3)
        if (ht3%no3 < 1.e-6) ht3%no3 = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Nitrogen fraction $\alpha_1$ | `ch_nut(jnut)%ai1` | [alg\_n](../../../../introduction-1/channels/nutrients.cha/alg_n.md); 0.08 when the entry is zero or negative |
| Oxidation rate $\beta_{N,2}$ (1/day) | `bc2_k`, `bc2_m` | [Nitrite](nitrite.md) |
| Uptake fraction $fr_{\text{NH4}}$ | `f1` | [Ammonium](ammonium.md) |
| Growth rate $\mu_a$, algal biomass $\text{algae}$ | `gra`, `alg_m` | The uptake term is not used |
| Concentration $\text{NO2}_{\text{str}}$ (mg/L) | `ht3%no2` | Incoming concentration |
| Change $\Delta\text{NO3}_{\text{str}}$ (mg/L) | No separate variable | Zero in the QUAL2E routine |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |

### Changes from SWAT 2009

SWAT 2009 increased nitrate by nitrite oxidation and reduced it by algal uptake (equation 7:3.2.10). SWAT+ omits the uptake, and its solver returns the incoming concentration. A basin option replaces the result with the [simplified exchange](../README.md).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.2.4, Eq. 7:3.2.10 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
