# Organic Phosphorus

The amount of organic phosphorus in the stream may be increased by the conversion of algal biomass phosphorus to organic phosphorus. Organic phosphorus concentration in the stream may be decreased by the conversion of organic phosphorus to soluble inorganic phosphorus or the settling of organic phosphorus with sediment. The change in organic phosphorus for a given day is:

$$\Delta \text{orgP}_{\text{str}} = \left( \alpha_2 \cdot \rho_a \cdot \text{algae} - \beta_{P,4} \cdot \text{orgP}_{\text{str}} - \sigma_5 \cdot \text{orgP}_{\text{str}} \right) \cdot TT \qquad \text{7:3.3.1}$$

where $\Delta \text{orgP}_{\text{str}}$ is the change in organic phosphorus concentration ($\text{mg P/L}$), $\alpha_2$ is the user-defined fraction of algal biomass that is phosphorus ($\text{mg P/mg alg}$), $\rho_a$ is the local respiration or death rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$), $\beta_{P,4}$ is the rate constant for mineralization of organic phosphorus ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{orgP}_{\text{str}}$ is the organic phosphorus concentration at the beginning of the day ($\text{mg P/L}$), $\sigma_5$ is the rate coefficient for organic phosphorus settling ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$). Equation 7:3.1.17 describes the calculation of the local respiration rate of algae, and Chapter 7:1 reviews travel time.

The user defines the local rate constant for mineralization of organic phosphorus at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\beta_{P,4} = \beta_{P,4,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.3.2}$$

where $\beta_{P,4}$ is the local rate constant for organic phosphorus mineralization ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\beta_{P,4,20}$ is the rate constant at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

The user defines the rate coefficient for organic phosphorus settling at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\sigma_5 = \sigma_{5,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.3.3}$$

where $\sigma_5$ is the local settling rate for organic phosphorus ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\sigma_{5,20}$ is the settling rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

### Source Code Implementation

**Classification: Significantly modified (`ch_watqual4` omits algal respiration P transfer, divides `rs5` settling by `rchdep`, and `wq_semianalyt` bypasses `ht3%sedp` updates whenever `tday <= rt_delt`).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates temperature-adjusted `bc4_k` and `rs5_k` (divided by `rchdep` when `rchdep > 0.001` m), passes `factm = bc4_m` (without algal respiration organic P gain) and `factk = -rs5_k` to `wq_semianalyt`, and exits with `ht3%sedp` unchanged whenever `tday <= rt_delt` (or `ht3%sedp = 0.` if `< 1.e-6`):

[ch_watqual4.f90#L305-L314](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L305-L314)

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
| $\alpha_2$ (`mg P/mg alg`) | `ch_nut(jnut)%ai2` (unused in `sedp`) | [alg\_p](../../../../introduction-1/channels/nutrients.cha/alg_p.md) in `nutrients.cha` |
| $\rho_{a,20}$ (`1/day`) | `ch_nut(jnut)%rhoq` (unused in `sedp`) | [alg\_resp](../../../../introduction-1/channels/nutrients.cha/alg_resp.md) in `nutrients.cha` |
| $\beta_{P,4,20}$ (`1/day`) | `ch_nut(jnut)%bc4` (`default 0.35`) | [ptlp\_solp](../../../../introduction-1/channels/nutrients.cha/ptlp_solp.md) in `nutrients.cha` |
| $\sigma_5$ (`1/day`) | `rs5_k = Theta(rs5, thrs5, wtmp) / rchdep` | [ptlp\_stl](../../../../introduction-1/channels/nutrients.cha/ptlp_stl.md) divided by `rchdep > 0.001` |
| $\text{orgP}_{\text{str}}$ update | Bypassed when `tday <= rt_delt` | `wq_semianalyt` returns `ht3%sedp` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
