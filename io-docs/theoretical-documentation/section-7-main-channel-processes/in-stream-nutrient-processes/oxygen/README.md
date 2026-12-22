# Oxygen

An adequate dissolved oxygen concentration is a basic requirement for a healthy aquatic ecosystem. Dissolved oxygen concentrations in streams are a function of atmospheric reaeration, photosynthesis, plant and animal respiration, benthic (sediment) demand, biochemical oxygen demand, nitrification, salinity, and temperature. The change in dissolved oxygen concentration on a given day is calculated:

$$
\Delta Ox_{\text{str}} = \left( \kappa_2 \cdot (Ox_{\text{sat}} - Ox_{\text{str}}) + (\alpha_3 \cdot \mu_a - \alpha_4 \cdot \rho_a) \cdot \text{algae} - \kappa_1 \cdot \text{cbod} - \frac{\kappa_4}{1000 \cdot \text{depth}} - \alpha_5 \cdot \beta_{N,1} \cdot \text{NH4}_{\text{str}} - \alpha_6 \cdot \beta_{N,2} \cdot \text{NO2}_{\text{str}} \right) \cdot TT \qquad \text{7:3.5.1}
$$

where:

- $\Delta Ox_{\text{str}}$ is the change in dissolved oxygen concentration ($\text{mg O}_{2}\text{/L}$).
- $\kappa_2$ is the reaeration rate for Fickian diffusion ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $Ox_{\text{sat}}$ is the saturation oxygen concentration ($\text{mg O}_{2}\text{/L}$).
- $Ox_{\text{str}}$ is the dissolved oxygen concentration in the stream ($\text{mg O}_{2}\text{/L}$).
- $\alpha_3$ is the user-defined rate of oxygen production per unit of algal photosynthesis ($\text{mg O}_{2}\text{/mg alg}$).
- $\mu_a$ is the local specific growth rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\alpha_4$ is the user-defined rate of oxygen uptake per unit of algae respired ($\text{mg O}_{2}\text{/mg alg}$).
- $\rho_a$ is the local respiration or death rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$).
- $\kappa_1$ is the CBOD deoxygenation rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{cbod}$ is the carbonaceous biological oxygen demand concentration ($\text{mg CBOD/L}$).
- $\kappa_4$ is the sediment oxygen demand rate ($\text{mg O}_{2}/(\text{m}^2\cdot\text{day})$ or $\text{mg O}_{2}/(\text{m}^2\cdot\text{hr})$).
- $\text{depth}$ is the depth of water in the channel ($\text{m}$).
- $\alpha_5$ is the user-defined rate of oxygen uptake per unit $\text{NH}_{4}^+$ oxidation ($\text{mg O}_{2}\text{/mg N}$).
- $\beta_{N,1}$ is the rate constant for biological oxidation of ammonia nitrogen ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{NH4}_{\text{str}}$ is the ammonium concentration ($\text{mg N/L}$).
- $\alpha_6$ is the user-defined rate of oxygen uptake per unit $\text{NO}_{2}^-$ oxidation ($\text{mg O}_{2}\text{/mg N}$).
- $\beta_{N,2}$ is the rate constant for biological oxidation of nitrite to nitrate ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{NO2}_{\text{str}}$ is the nitrite concentration ($\text{mg N/L}$).
- $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$).

Equations 7:3.1.14, 7:3.1.15, 7:3.2.5, 7:3.2.9, and 7:3.4.2 compute $\mu_a$, $\rho_a$, $\beta_{N,1}$, $\beta_{N,2}$, and $\kappa_1$. Chapter 7:1 reviews depth and travel time.

The user defines the sediment oxygen demand rate at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$
\kappa_4 = \kappa_{4,20} \cdot 1.060^{(T_{\text{water}} - 20)} \qquad \text{7:3.5.2}
$$

where:

- $\kappa_4$ is the sediment oxygen demand rate ($\text{mg O}_{2}/(\text{m}^2\cdot\text{day})$ or $\text{mg O}_{2}/(\text{m}^2\cdot\text{hr})$).
- $\kappa_{4,20}$ is the sediment oxygen demand rate at $20\,^\circ\text{C}$.
- $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.5.1 Dissolved oxygen balance | $\Delta Ox_{\text{str}} = \left( \kappa_2 \cdot (Ox_{\text{sat}} - Ox_{\text{str}}) + (\alpha_3 \cdot \mu_a - \alpha_4 \cdot \rho_a) \cdot \text{algae} - \kappa_1 \cdot \text{cbod} - \frac{\kappa_4}{1000 \cdot \text{depth}} - \alpha_5 \cdot \beta_{N,1} \cdot \text{NH4}_{\text{str}} - \alpha_6 \cdot \beta_{N,2} \cdot \text{NO2}_{\text{str}} \right) \cdot TT$ | **Modified**. Algal and sediment terms are omitted, and an organic nitrogen settling rate is subtracted in their place (suspected bug). The solver returns the incoming concentration in every step, so the balance has no effect. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L272-L280) |
| 7:3.5.2 Sediment oxygen demand rate | $\kappa_4 = \kappa_{4,20} \cdot 1.060^{(T_{\text{water}} - 20)}$ | **Direct**. The rate enters a variable that is not used. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L118) [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L131-L132) |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) computes benthic oxygen demand `rk4_s` and sediment-adjusted dissolved oxygen `disoxin` (which is never passed to `wq_semianalyt`):

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L118)

```fortran
      rk4_s =  Theta(ch_nut(jnut)%rk4,thrk4,wtmp) * ben_area    !ch_hyd(jhyd)%l *ch_hyd(jhyd)%w * rt_delt
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L131-L132)

```fortran
        disoxin = ht3%dox - rk4_s / (ht1%flo * 1000.)   !m3*1000 l/m3 = liters
        disoxin = max (0., disoxin)
```

Later, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) computes algal oxygen term `alg_m_o2` (unused), assembles `factm = rk1_m + rk2_m - rs4_k + bc1_m * ai5 + bc2_m * ai6` (omitting `alg_m_o2`, subtracting organic N settling `rs4_k` instead of sediment oxygen demand, and using `bc1_m` derived from `-rk2_k`), and passes `ht3%dox` to `wq_semianalyt` (bypassed on `tday <= rt_delt`):

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L272-L274)

```fortran
        alg_m_o2 = ch_nut(jnut)%ai4 * alg_m2 + ch_nut(jnut)%ai3 * alg_m1

        factk = - rk2_k
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L278-L280)

```fortran
        factm = rk1_m + rk2_m - rs4_k + bc1_m * ch_nut(jnut)%ai5 + bc2_m * ch_nut(jnut)%ai6
        ht3%dox = wq_semianalyt (tday, rt_delt, factm, factk, ht3%dox, ht3%dox)
        if (ht3%dox <0.) ht3%dox = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Photosynthesis oxygen $\alpha_3$ | `ch_nut(jnut)%ai3` | [alg\_o2\_prod](../../../../introduction-1/channels/nutrients.cha/alg_o2_prod.md); 1.60 when the entry is zero or negative |
| Respiration oxygen $\alpha_4$ | `ch_nut(jnut)%ai4` | [alg\_o2\_resp](../../../../introduction-1/channels/nutrients.cha/alg_o2_resp.md); 2.0 when the entry is zero or negative |
| Ammonium oxygen demand $\alpha_5$ | `ch_nut(jnut)%ai5` | [o2\_nh3n](../../../../introduction-1/channels/nutrients.cha/o2_nh3n.md); 3.5 when the entry is zero or negative |
| Nitrite oxygen demand $\alpha_6$ | `ch_nut(jnut)%ai6` | [o2\_no2n](../../../../introduction-1/channels/nutrients.cha/o2_no2n.md); 1.07 when the entry is zero or negative |
| Sediment oxygen demand $\kappa_{4,20}$ ($\text{mg O}_{2}/(\text{m}^2\cdot\text{day})$) | `ch_nut(jnut)%rk4` | [ben\_bod](../../../../introduction-1/channels/nutrients.cha/ben_bod.md); 2.0 when the entry is zero or negative |
| Adjusted sediment demand $\kappa_4$ | `rk4_s` | Multiplied by the bed area; not used |
| Reaeration rate $\kappa_2$, deoxygenation rate $\kappa_1$ (1/day) | `rk2_k`, `rk1_k` | [Reaeration by Fickian Diffusion](reaeration/reaeration-by-fickian-diffusion.md), [Carbonaceous Biological Oxygen Demand](../carbonaceous-biological-oxygen-demand.md) |
| Saturation $Ox_{\text{sat}}$ (mg/L) | `soxy` | [Oxygen Saturation Concentration](oxygen-saturation-concentration.md) |
| Dissolved oxygen $Ox_{\text{str}}$ and its change $\Delta Ox_{\text{str}}$ (mg/L) | `ht3%dox` | Incoming concentration limited to 0.001–30 mg/L |
| Growth rate $\mu_a$, respiration rate $\rho_a$, algal biomass $\text{algae}$ | `alg_m_o2` | Not used in this balance |
| Oxidation rates $\beta_{N,1}$, $\beta_{N,2}$ (1/day) | `bc1_m`, `bc2_m` | Zero in every step |
| Concentrations $\text{NH4}_{\text{str}}$, $\text{NO2}_{\text{str}}$, $\text{cbod}$ (mg/L) | `ht3%nh3`, `ht3%no2`, `ht3%cbod` | Incoming concentrations |
| Depth $\text{depth}$ (m) | `rchdep` | Rating curve at the mean daily inflow rate |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |
| Water temperature $T_{\text{water}}$ (°C) | `wtmp` | Air-temperature regression, at least 0.1 °C |

### Changes from SWAT 2009

SWAT 2009 combined all sources and sinks over the travel time. In SWAT+, the solver returns the incoming oxygen concentration after it has been limited to 0.001–30 mg/L.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.5, Eq. 7:3.5.1–7:3.5.2 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
