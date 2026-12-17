# Oxygen

An adequate dissolved oxygen concentration is a basic requirement for a healthy aquatic ecosystem. Dissolved oxygen concentrations in streams are a function of atmospheric reaeration, photosynthesis, plant and animal respiration, benthic (sediment) demand, biochemical oxygen demand, nitrification, salinity, and temperature. The change in dissolved oxygen concentration on a given day is calculated:

$$\Delta Ox_{\text{str}} = \left( \kappa_2 \cdot (Ox_{\text{sat}} - Ox_{\text{str}}) + (\alpha_3 \cdot \mu_a - \alpha_4 \cdot \rho_a) \cdot \text{algae} - \kappa_1 \cdot \text{cbod} - \frac{\kappa_4}{1000 \cdot \text{depth}} - \alpha_5 \cdot \beta_{N,1} \cdot \text{NH4}_{\text{str}} - \alpha_6 \cdot \beta_{N,2} \cdot \text{NO2}_{\text{str}} \right) \cdot TT \qquad \text{7:3.5.1}$$

where $\Delta Ox_{\text{str}}$ is the change in dissolved oxygen concentration ($\text{mg O}_{2}\text{/L}$), $\kappa_2$ is the reaeration rate for Fickian diffusion ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $Ox_{\text{sat}}$ is the saturation oxygen concentration ($\text{mg O}_{2}\text{/L}$), $Ox_{\text{str}}$ is the dissolved oxygen concentration in the stream ($\text{mg O}_{2}\text{/L}$), $\alpha_3$ is the user-defined rate of oxygen production per unit of algal photosynthesis ($\text{mg O}_{2}\text{/mg alg}$), $\mu_a$ is the local specific growth rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\alpha_4$ is the user-defined rate of oxygen uptake per unit of algae respired ($\text{mg O}_{2}\text{/mg alg}$), $\rho_a$ is the local respiration or death rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$), $\kappa_1$ is the CBOD deoxygenation rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{cbod}$ is the carbonaceous biological oxygen demand concentration ($\text{mg CBOD/L}$), $\kappa_4$ is the sediment oxygen demand rate ($\text{mg O}_{2}/(\text{m}^2\cdot\text{day})$ or $\text{mg O}_{2}/(\text{m}^2\cdot\text{hr})$), $\text{depth}$ is the depth of water in the channel ($\text{m}$), $\alpha_5$ is the user-defined rate of oxygen uptake per unit $\text{NH}_{4}^+$ oxidation ($\text{mg O}_{2}\text{/mg N}$), $\beta_{N,1}$ is the rate constant for biological oxidation of ammonia nitrogen ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{NH4}_{\text{str}}$ is the ammonium concentration ($\text{mg N/L}$), $\alpha_6$ is the user-defined rate of oxygen uptake per unit $\text{NO}_{2}^-$ oxidation ($\text{mg O}_{2}\text{/mg N}$), $\beta_{N,2}$ is the rate constant for biological oxidation of nitrite to nitrate ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{NO2}_{\text{str}}$ is the nitrite concentration ($\text{mg N/L}$), and $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$). Equations 7:3.1.16, 7:3.1.17, 7:3.2.5, 7:3.2.9, and 7:3.4.2 compute $\mu_a$, $\rho_a$, $\beta_{N,1}$, $\beta_{N,2}$, and $\kappa_1$, and Chapter 7:1 reviews depth and travel time.

The user defines the sediment oxygen demand rate at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\kappa_4 = \kappa_{4,20} \cdot 1.060^{(T_{\text{water}} - 20)} \qquad \text{7:3.5.2}$$

where $\kappa_4$ is the sediment oxygen demand rate ($\text{mg O}_{2}/(\text{m}^2\cdot\text{day})$ or $\text{mg O}_{2}/(\text{m}^2\cdot\text{hr})$), $\kappa_{4,20}$ is the sediment oxygen demand rate at $20\,^\circ\text{C}$, and $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

### Source Code Implementation

**Classification: Significantly modified (`ch_watqual4` computes unused `rk4_s`, `disoxin`, and `alg_m_o2`, erroneously subtracts `rs4_k` in `factm`, passes `ht3%dox` rather than `disoxin` to `wq_semianalyt`, and returns incoming clamped `ht3%dox` unchanged when `tday <= rt_delt`).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) computes benthic oxygen demand `rk4_s` and sediment-adjusted dissolved oxygen `disoxin` (which is never passed to `wq_semianalyt`):

[ch_watqual4.f90#L49](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L49)

```fortran
      real :: thrk4 = 1.060
```

[ch_watqual4.f90#L118](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L118)

```fortran
      rk4_s =  Theta(ch_nut(jnut)%rk4,thrk4,wtmp) * ben_area    !ch_hyd(jhyd)%l *ch_hyd(jhyd)%w * rt_delt
```

[ch_watqual4.f90#L131-L132](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L131-L132)

```fortran
        disoxin = ht3%dox - rk4_s / (ht1%flo * 1000.)   !m3*1000 l/m3 = liters
        disoxin = max (0., disoxin)
```

Later, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) computes algal oxygen term `alg_m_o2` (unused), assembles `factm = rk1_m + rk2_m - rs4_k + bc1_m * ai5 + bc2_m * ai6` (omitting `alg_m_o2`, subtracting organic N settling `rs4_k` instead of sediment oxygen demand, and using `bc1_m` derived from `-rk2_k`), and passes `ht3%dox` to `wq_semianalyt` (bypassed on `tday <= rt_delt`):

[ch_watqual4.f90#L272-L274](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L272-L274)

```fortran
        alg_m_o2 = ch_nut(jnut)%ai4 * alg_m2 + ch_nut(jnut)%ai3 * alg_m1

        factk = - rk2_k
```

[ch_watqual4.f90#L278-L280](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L278-L280)

```fortran
        factm = rk1_m + rk2_m - rs4_k + bc1_m * ch_nut(jnut)%ai5 + bc2_m * ch_nut(jnut)%ai6
        ht3%dox = wq_semianalyt (tday, rt_delt, factm, factk, ht3%dox, ht3%dox)
        if (ht3%dox <0.) ht3%dox = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\kappa_{2,20}$ (`1/day`) | `ch_nut(jnut)%rk2` | [air\_rt](../../../../introduction-1/channels/nutrients.cha/air_rt.md) in `nutrients.cha` |
| $\alpha_3$, $\alpha_4$ (`mg O2/mg alg`) | `ch_nut(jnut)%ai3`, `ai4` (`alg_m_o2` unused) | [alg\_o2\_prod](../../../../introduction-1/channels/nutrients.cha/alg_o2_prod.md), [alg\_o2\_resp](../../../../introduction-1/channels/nutrients.cha/alg_o2_resp.md) in `nutrients.cha` |
| $\kappa_{1,20}$ (`1/day`) | `ch_nut(jnut)%rk1` | [cbn\_bod\_co](../../../../introduction-1/channels/nutrients.cha/cbn_bod_co.md) in `nutrients.cha` |
| $\kappa_{4,20}$ (`mg O2/(m^2*day)`) | `ch_nut(jnut)%rk4` (`disoxin` unused) | [ben\_bod](../../../../introduction-1/channels/nutrients.cha/ben_bod.md) (`factm` subtracts `rs4_k` instead) |
| $\alpha_5$, $\alpha_6$ (`mg O2/mg N`) | `ch_nut(jnut)%ai5`, `ch_nut(jnut)%ai6` | [o2\_nh3n](../../../../introduction-1/channels/nutrients.cha/o2_nh3n.md), [o2\_no2n](../../../../introduction-1/channels/nutrients.cha/o2_no2n.md) in `nutrients.cha` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
