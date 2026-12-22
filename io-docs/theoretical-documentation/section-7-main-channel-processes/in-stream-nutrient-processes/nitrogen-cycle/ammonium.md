# Ammonium

The amount of ammonium ($\text{NH}_{4}^+$) in the stream may be increased by the mineralization of organic nitrogen and diffusion of ammonium from the streambed sediments. The ammonium concentration in the stream may be decreased by the conversion of $\text{NH}_{4}^+$ to $\text{NO}_{2}^-$ or the uptake of $\text{NH}_{4}^+$ by algae. The change in ammonium for a given day is:

$$
\Delta \text{NH4}_{\text{str}} = \left( \beta_{N,3} \cdot \text{orgN}_{\text{str}} - \beta_{N,1} \cdot \text{NH4}_{\text{str}} + \frac{\sigma_3}{1000 \cdot \text{depth}} - fr_{\text{NH4}} \cdot \alpha_1 \cdot \mu_a \cdot \text{algae} \right) \cdot TT \qquad \text{7:3.2.4}
$$

where:

- $\Delta \text{NH4}_{\text{str}}$ is the change in ammonium concentration ($\text{mg N/L}$).
- $\beta_{N,3}$ is the rate constant for hydrolysis of organic nitrogen to ammonia nitrogen ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{orgN}_{\text{str}}$ is the organic nitrogen concentration at the beginning of the day ($\text{mg N/L}$).
- $\beta_{N,1}$ is the rate constant for biological oxidation of ammonia nitrogen ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{NH4}_{\text{str}}$ is the ammonium concentration at the beginning of the day ($\text{mg N/L}$).
- $\sigma_3$ is the benthos (sediment) source rate for ammonium ($\text{mg N}/(\text{m}^2\cdot\text{day})$ or $\text{mg N}/(\text{m}^2\cdot\text{hr})$).
- $\text{depth}$ is the depth of water in the channel ($\text{m}$).
- $fr_{\text{NH4}}$ is the fraction of algal nitrogen uptake from the ammonium pool.
- $\alpha_1$ is the fraction of algal biomass that is nitrogen ($\text{mg N/mg alg}$).
- $\mu_a$ is the local growth rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$).
- $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$).

Equation 7:3.2.2 calculates $\beta_{N,3}$, Equation 7:3.1.14 calculates $\mu_a$, and Chapter 7:1 reviews depth and travel time.

The rate constant for biological oxidation of ammonia nitrogen varies as a function of in-stream oxygen concentration and temperature:

$$
\beta_{N,1} = \beta_{N,1,20} \cdot (1 - \exp[-0.6 \cdot Ox_{\text{str}}]) \cdot 1.083^{(T_{\text{water}} - 20)} \qquad \text{7:3.2.5}
$$

where:

- $\beta_{N,1}$ is the rate constant for biological oxidation of ammonia nitrogen ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\beta_{N,1,20}$ is the rate constant at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $Ox_{\text{str}}$ is the dissolved oxygen concentration in the stream ($\text{mg O}_{2}\text{/L}$).
- $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

The factor $(1 - \exp[-0.6 \cdot Ox_{\text{str}}])$ inhibits nitrification at low dissolved oxygen concentrations.

The user defines the benthos source rate for ammonium at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$
\sigma_3 = \sigma_{3,20} \cdot 1.074^{(T_{\text{water}} - 20)} \qquad \text{7:3.2.6}
$$

where:

- $\sigma_3$ is the benthos (sediment) source rate for ammonium ($\text{mg N}/(\text{m}^2\cdot\text{day})$ or $\text{mg N}/(\text{m}^2\cdot\text{hr})$).
- $\sigma_{3,20}$ is the benthos source rate at $20\,^\circ\text{C}$.
- $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

The fraction of algal nitrogen uptake from the ammonium pool is calculated:

$$
fr_{\text{NH4}} = \frac{f_{\text{NH4}} \cdot \text{NH4}_{\text{str}}}{f_{\text{NH4}} \cdot \text{NH4}_{\text{str}} + (1 - f_{\text{NH4}}) \cdot \text{NO3}_{\text{str}}} \qquad \text{7:3.2.7}
$$

where:

- $fr_{\text{NH4}}$ is the fraction of algal nitrogen uptake from the ammonium pool.
- $f_{\text{NH4}}$ is the preference factor for ammonia nitrogen.
- $\text{NH4}_{\text{str}}$ is the ammonium concentration at the beginning of the day ($\text{mg N/L}$).
- $\text{NO3}_{\text{str}}$ is the nitrate concentration ($\text{mg N/L}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.2.4 Ammonium balance | $\Delta \text{NH4}_{\text{str}} = \left( \beta_{N,3} \cdot \text{orgN}_{\text{str}} - \beta_{N,1} \cdot \text{NH4}_{\text{str}} + \frac{\sigma_3}{1000 \cdot \text{depth}} - fr_{\text{NH4}} \cdot \alpha_1 \cdot \mu_a \cdot \text{algae} \right) \cdot TT$ | **Modified**. Only benthic release changes the concentration. It is applied without the travel time. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L134) [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L285-L288) |
| 7:3.2.5 Oxidation rate | $\beta_{N,1} = \beta_{N,1,20} \cdot (1 - \exp[-0.6 \cdot Ox_{\text{str}}]) \cdot 1.083^{(T_{\text{water}} - 20)}$ | **Modified**. The oxygen factor is computed but not applied, and the adjusted rate is doubled. The rate has no effect on the result. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L151-L153) [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L254-L256) |
| 7:3.2.6 Benthic source rate | $\sigma_3 = \sigma_{3,20} \cdot 1.074^{(T_{\text{water}} - 20)}$ | **Modified**. The bed area multiplies a width in meters by a length in kilometers (suspected bug). [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L117) [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L134) |
| 7:3.2.7 Uptake fraction from ammonium | $fr_{\text{NH4}} = \frac{f_{\text{NH4}} \cdot \text{NH4}_{\text{str}}}{f_{\text{NH4}} \cdot \text{NH4}_{\text{str}} + (1 - f_{\text{NH4}}) \cdot \text{NO3}_{\text{str}}}$ | **Direct**. The uptake that uses this fraction is not applied. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L218-L221) |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) injects temperature-adjusted benthic ammonium load `rs3_s` directly into `ammoin` (`mg N/L`), where `ben_area = sd_ch(ich)%chw * sd_ch(ich)%chl` multiplies width in `m` by length in `km` (instead of `m^2`):

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L117)

```fortran
      rs3_s =  Theta(ch_nut(jnut)%rs3,thrs3,wtmp) * ben_area    !ch_hyd(jhyd)%l *ch_hyd(jhyd)%w * rt_delt
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L134)

```fortran
        ammoin = ht3%nh3 + rs3_s / (ht1%flo * 1000.)
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) clamps `ht3%dox` to `[0.001, 30.]` and computes nitrification inhibition `cordo` (Equation 7:3.2.5), though `cordo` is never applied to `bc1_k` (nor to `bc2_k`):

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L151-L153)

```fortran
        if (ht3%dox < 0.001) ht3%dox = 0.001
        if (ht3%dox > 30.) ht3%dox = 30.
        cordo = 1.0 - Exp(-0.6 * ht3%dox)
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) computes `f1` (Equation 7:3.2.7 with `+ 1.e-6` denominator floor) and algal uptake `alg_nh4_m`, which is never included in the `ht3%nh3` update:

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L218-L219)

```fortran
        f1 = ch_nut(jnut)%p_n * ht3%nh3 / (ch_nut(jnut)%p_n * ht3%nh3 +       &
                          (1. - ch_nut(jnut)%p_n) * ht3%no3 + 1.e-6)
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L221)

```fortran
        alg_nh4_m = -alg_m * f1 * ch_nut(jnut)%ai1
```

Finally, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) assigns `factk = -bc1_k` and `factm = bc1_m - bc3_m` (without `alg_nh4_m`), passes `0.` instead of `factk` as `prock` to `wq_semianalyt`, and exits with `ht3%nh3 = ammoin` whenever `tday <= rt_delt` (floored at `1.e-6`):

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L285-L288)

```fortran
        factk = -bc1_k
        factm = bc1_m - bc3_m
        ht3%nh3 = wq_semianalyt (tday, rt_delt, factm, 0., ht3%nh3, ammoin)
        if (ht3%nh3 < 1.e-6) ht3%nh3 = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Oxidation rate $\beta_{N,1,20}$ (1/day) | `ch_nut(jnut)%bc1` | [nh3n\_no2n](../../../../introduction-1/channels/nutrients.cha/nh3n_no2n.md); 0.55 when the entry is zero or negative |
| Benthic source $\sigma_{3,20}$ ($\text{mg N}/(\text{m}^2\cdot\text{day})$) | `ch_nut(jnut)%rs3` | [ben\_nh3n](../../../../introduction-1/channels/nutrients.cha/ben_nh3n.md); 0.5 when the entry is zero or negative |
| Preference factor $f_{\text{NH4}}$ | `ch_nut(jnut)%p_n` | [nh3\_pref](../../../../introduction-1/channels/nutrients.cha/nh3_pref.md); 0.5 when the entry is zero or negative |
| Nitrogen fraction $\alpha_1$ | `ch_nut(jnut)%ai1` | [alg\_n](../../../../introduction-1/channels/nutrients.cha/alg_n.md); 0.08 when the entry is zero or negative |
| Oxidation rate $\beta_{N,1}$, hydrolysis rate $\beta_{N,3}$ (1/day) | `bc1_k`, `bc3_k` | Doubled after the temperature adjustment |
| Benthic source $\sigma_3$ | `rs3_s` | Multiplied by the bed area |
| Uptake fraction $fr_{\text{NH4}}$ | `f1` | Calculated; the uptake term is not used |
| Growth rate $\mu_a$, algal biomass $\text{algae}$ | `gra`, `algin` | Not used in this balance |
| Oxygen $Ox_{\text{str}}$ (mg/L) | `ht3%dox` | Limited to 0.001–30 mg/L |
| Concentrations $\text{NH4}_{\text{str}}$, $\text{orgN}_{\text{str}}$, $\text{NO3}_{\text{str}}$ (mg/L) | `ht3%nh3`, `ht3%orgn`, `ht3%no3` | Incoming concentrations |
| Change $\Delta\text{NH4}_{\text{str}}$ (mg/L) | `ammoin - ht3%nh3` | Benthic release only |
| Depth $\text{depth}$ (m) | `rchdep` | Rating curve at the mean daily inflow rate |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |
| Water temperature $T_{\text{water}}$ (°C) | `wtmp` | Air-temperature regression, at least 0.1 °C |

### Changes from SWAT 2009

SWAT 2009 combined hydrolysis, oxidation, benthic release, and algal uptake over the travel time. In SWAT+, only benthic release changes the ammonium concentration. Algal uptake and the oxygen factor are computed but not used.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.2.2, Eq. 7:3.2.4–7:3.2.7 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
