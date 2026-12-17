# Organic Nitrogen

The amount of organic nitrogen in the stream may be increased by the conversion of algal biomass nitrogen to organic nitrogen. Organic nitrogen concentration in the stream may be decreased by the conversion of organic nitrogen to ammonium or the settling of organic nitrogen with sediment. The change in organic nitrogen for a given day is:

$$\Delta \text{orgN}_{\text{str}} = \left( \alpha_1 \cdot \rho_a \cdot \text{algae} - \beta_{N,3} \cdot \text{orgN}_{\text{str}} - \sigma_4 \cdot \text{orgN}_{\text{str}} \right) \cdot TT \qquad \text{7:3.2.1}$$

where $\Delta \text{orgN}_{\text{str}}$ is the change in organic nitrogen concentration ($\text{mg N/L}$), $\alpha_1$ is the user-defined fraction of algal biomass that is nitrogen ($\text{mg N/mg alg}$), $\rho_a$ is the local respiration or death rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$), $\beta_{N,3}$ is the rate constant for hydrolysis of organic nitrogen to ammonia nitrogen ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{orgN}_{\text{str}}$ is the organic nitrogen concentration at the beginning of the day ($\text{mg N/L}$), $\sigma_4$ is the rate coefficient for organic nitrogen settling ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$). Equation 7:3.1.17 describes the calculation of the local respiration rate of algae, and Chapter 7:1 reviews travel time.

The user defines the local rate constant for hydrolysis of organic nitrogen to ammonium at $20\,^\circ\text{C}$, which is adjusted to local water temperature:

$$\beta_{N,3} = \beta_{N,3,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.2.2}$$

where $\beta_{N,3}$ is the local rate constant for hydrolysis of organic nitrogen ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\beta_{N,3,20}$ is the rate constant at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

The user defines the rate coefficient for organic nitrogen settling at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\sigma_4 = \sigma_{4,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.2.3}$$

where $\sigma_4$ is the local settling rate for organic nitrogen ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\sigma_{4,20}$ is the settling rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

### Source Code Implementation

**Classification: Significantly modified (`ch_watqual4` doubles `bc3_k` and divides `rs4` by `rchdep`, omits the algal-respiration organic N source, and `wq_semianalyt` bypasses `ht3%orgn` whenever `tday <= rt_delt`).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates `bc1_k` and `bc3_k`, doubles both rates (`bc3_k * 2.`), divides `Theta(rs4, thrs4, wtmp)` by `rchdep` when `rchdep > 0.001` m, and calls `wq_k2m` and `wq_semianalyt` with `factm = bc3_m` (omitting algal respiration organic N production):

[ch_watqual4.f90#L254-L265](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L254-L265)

```fortran
        bc1_k = Theta(ch_nut(jnut)%bc1,thbc1,wtmp)
        bc3_k = Theta(ch_nut(jnut)%bc3,thbc3,wtmp)
        bc1_k = bc1_k * 2.
        bc3_k = bc3_k * 2.
        rs4_k = 0.
        if (rchdep > 0.001)  rs4_k = Theta (ch_nut(jnut)%rs4, thrs4, wtmp) / rchdep

        bc3_m = wq_k2m (tday, rt_delt, -bc3_k, ht3%orgn, ht3%orgn)
        factk = -rs4_k
        factm = bc3_m
        ht3%orgn = wq_semianalyt (tday, rt_delt, factm, factk, ht3%orgn, ht3%orgn)
        if (ht3%orgn <0.) ht3%orgn = 0.
```

Because `tday <= rt_delt`, `bc3_m = 0.` and `ht3%orgn` returns unchanged from `wq_semianalyt` (and is overwritten when `bsn_cc%qual2e == 1`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\alpha_1$ (`mg N/mg alg`) | `ch_nut(jnut)%ai1` (unused for `orgn`) | [alg\_n](../../../../introduction-1/channels/nutrients.cha/alg_n.md) in `nutrients.cha` |
| $\rho_{a,20}$ (`1/day`) | `ch_nut(jnut)%rhoq` (unused for `orgn`) | [alg\_resp](../../../../introduction-1/channels/nutrients.cha/alg_resp.md) in `nutrients.cha` |
| $\beta_{N,3}$ (`1/day`) | `bc3_k = 2. * Theta(bc3, thbc3, wtmp)` | [ptln\_nh3n](../../../../introduction-1/channels/nutrients.cha/ptln_nh3n.md) doubled in `ch_watqual4` |
| $\sigma_4$ (`1/day`) | `rs4_k = Theta(rs4, thrs4, wtmp) / rchdep` | [ptln\_stl](../../../../introduction-1/channels/nutrients.cha/ptln_stl.md) divided by depth (`rchdep > 0.001`) |
| $\text{orgN}_{\text{str}}$ update | Bypassed when `tday <= rt_delt` | `wq_semianalyt` returns `ht3%orgn` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
