# Oxygen

An adequate dissolved oxygen concentration is a basic requirement for a healthy aquatic ecosystem. Dissolved oxygen concentrations in streams are a function of atmospheric reaeration, photosynthesis, plant and animal respiration, benthic (sediment) demand, biochemical oxygen demand, nitrification, salinity, and temperature. The change in dissolved oxygen concentration on a given day is calculated:

$$\Delta Ox_{\text{str}} = \left( \kappa_2 \cdot (Ox_{\text{sat}} - Ox_{\text{str}}) + (\alpha_3 \cdot \mu_a - \alpha_4 \cdot \rho_a) \cdot \text{algae} - \kappa_1 \cdot \text{cbod} - \frac{\kappa_4}{1000 \cdot \text{depth}} - \alpha_5 \cdot \beta_{N,1} \cdot \text{NH4}_{\text{str}} - \alpha_6 \cdot \beta_{N,2} \cdot \text{NO2}_{\text{str}} \right) \cdot TT \qquad \text{7:3.5.1}$$

where:

- $\Delta Ox_{\text{str}}$ is the change in dissolved oxygen concentration (mg O₂/L).
- $\kappa_2$ is the reaeration rate for Fickian diffusion (day⁻¹ or hr⁻¹).
- $Ox_{\text{sat}}$ is the saturation oxygen concentration (mg O₂/L).
- $Ox_{\text{str}}$ is the dissolved oxygen concentration in the stream (mg O₂/L).
- $\alpha_3$ is the oxygen produced per unit of algal photosynthesis (mg O₂/mg alg).
- $\mu_a$ is the local growth rate of algae (day⁻¹ or hr⁻¹).
- $\alpha_4$ is the oxygen used per unit of algae respired (mg O₂/mg alg).
- $\rho_a$ is the local respiration or death rate of algae (day⁻¹ or hr⁻¹).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day (mg alg/L).
- $\kappa_1$ is the CBOD deoxygenation rate (day⁻¹ or hr⁻¹).
- $\text{cbod}$ is the CBOD concentration (mg CBOD/L).
- $\kappa_4$ is the sediment oxygen demand rate (mg O₂/m²·day or mg O₂/m²·hr).
- $\text{depth}$ is the depth of water in the channel (m).
- $\alpha_5$ is the oxygen used per unit of ammonium oxidized (mg O₂/mg N).
- $\beta_{N,1}$ is the rate constant for biological oxidation of ammonia nitrogen (day⁻¹ or hr⁻¹).
- $\text{NH4}_{\text{str}}$ is the ammonium concentration (mg N/L).
- $\alpha_6$ is the oxygen used per unit of nitrite oxidized (mg O₂/mg N).
- $\beta_{N,2}$ is the rate constant for biological oxidation of nitrite to nitrate (day⁻¹ or hr⁻¹).
- $\text{NO2}_{\text{str}}$ is the nitrite concentration (mg N/L).
- $TT$ is the flow travel time in the reach segment (day or hr).

The other terms are described on their own pages: [saturation concentration](oxygen-saturation-concentration.md), [reaeration](reaeration/README.md), [algal growth rate](../algae/algal-growth/local-specific-growth-rate-of-algae.md), [algal respiration rate](../algae/algal-growth/local-respiration-rate-of-algae.md), [ammonium](../nitrogen-cycle/ammonium.md), [nitrite](../nitrogen-cycle/nitrite.md), [CBOD](../carbonaceous-biological-oxygen-demand.md), and [travel time](../../water-routing/flow-rate-and-velocity.md).

The user defines the sediment oxygen demand rate at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\kappa_4 = \kappa_{4,20} \cdot 1.060^{(T_{\text{water}} - 20)} \qquad \text{7:3.5.2}$$

where:

- $\kappa_4$ is the sediment oxygen demand rate (mg O₂/m²·day or mg O₂/m²·hr).
- $\kappa_{4,20}$ is the rate at 20 °C (mg O₂/m²·day or mg O₂/m²·hr).
- $T_{\text{water}}$ is the average water temperature (°C).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Change in dissolved oxygen | 7:3.5.1 | Transformed; see known implementation issues below. |
| Sediment oxygen demand rate | 7:3.5.2 | Transformed. The adjusted rate is multiplied by channel width and length. |

When inflow is greater than 10⁻⁶ m³/day and flow depth is greater than zero, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L151-L152) first limits the incoming concentration to the range 0.001 to 30 mg/L:

[ch_watqual4.f90#L151-L152](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L151-L152)

```fortran
        if (ht3%dox < 0.001) ht3%dox = 0.001
        if (ht3%dox > 30.) ht3%dox = 30.
```

It then assembles the oxygen terms and calls the solver:

[ch_watqual4.f90#L269-L280](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L269-L280)

```fortran
        rk2_m = Theta (ch_nut(jnut)%rk2, thrk2, wtmp) * soxy
        rk2_k = Theta (ch_nut(jnut)%rk2, thrk2, wtmp)

        alg_m_o2 = ch_nut(jnut)%ai4 * alg_m2 + ch_nut(jnut)%ai3 * alg_m1

        factk = - rk2_k
        bc2_k = -Theta (ch_nut(jnut)%bc2, thbc2, wtmp)
        bc1_m = wq_k2m (tday, rt_delt, factk, ht3%nh3, ammoin)
        bc2_m = wq_k2m (tday, rt_delt, bc2_k, ht3%no2, ht3%no2)
        factm = rk1_m + rk2_m - rs4_k + bc1_m * ch_nut(jnut)%ai5 + bc2_m * ch_nut(jnut)%ai6
        ht3%dox = wq_semianalyt (tday, rt_delt, factm, factk, ht3%dox, ht3%dox)
        if (ht3%dox <0.) ht3%dox = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta Ox_{\text{str}}$, $Ox_{\text{str}}$ | `ht3%dox` | Incoming concentration, limited to 0.001 to 30 mg/L |
| $\kappa_2$ | `rk2_k` | [air_rt](../../../../introduction-1/channels/nutrients.cha/air_rt.md); 1.0 if not positive |
| $Ox_{\text{sat}}$ | `soxy` | [Saturation concentration](oxygen-saturation-concentration.md) |
| $\alpha_3$, $\alpha_4$ | `ch_nut(jnut)%ai3`, `ch_nut(jnut)%ai4` | [alg_o2_prod](../../../../introduction-1/channels/nutrients.cha/alg_o2_prod.md), [alg_o2_resp](../../../../introduction-1/channels/nutrients.cha/alg_o2_resp.md) |
| $\mu_a$, $\rho_a$, $\text{algae}$ | `alg_m1`, `alg_m2` | Combined in `alg_m_o2`, which is not used |
| $\kappa_1$, $\text{cbod}$ | `rk1_m` | Zero under the solver limit above |
| $\kappa_4$, $\kappa_{4,20}$ | `rk4_s`, `ch_nut(jnut)%rk4` | [ben_bod](../../../../introduction-1/channels/nutrients.cha/ben_bod.md); 2.0 if not positive |
| $\text{depth}$ | No code value here | The sediment term is not in the sum |
| $\alpha_5$, $\alpha_6$ | `ch_nut(jnut)%ai5`, `ch_nut(jnut)%ai6` | [o2_nh3n](../../../../introduction-1/channels/nutrients.cha/o2_nh3n.md), [o2_no2n](../../../../introduction-1/channels/nutrients.cha/o2_no2n.md) |
| $\beta_{N,1}$, $\beta_{N,2}$, $\text{NH4}_{\text{str}}$, $\text{NO2}_{\text{str}}$ | `bc1_m`, `bc2_m` | Zero under the solver limit above |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |
| $TT$ | `tday` | Travel time in days, at most 1 |

The reaeration and sediment oxygen demand rates are also divided by the number of time steps per day when they are read.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Oxygen changes only through its limits:** The travel time never exceeds the time step, so [`wq_semianalyt.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the starting concentration; only the 0.001 to 30 mg/L limits change it, and the [outgoing load](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L341) is that concentration times the inflow volume (from source reading).
* **Algae are left out of the sum:** The algal oxygen term is calculated but not added ([`ch_watqual4.f90#L272-L278`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L272-L278)) (from source reading).
* **Wrong sediment term:** [`ch_watqual4.f90#L278`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L278) subtracts the organic nitrogen settling rate where sediment oxygen demand belongs; the sediment demand only lowers an [adjusted value](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L131-L132) that is not used (from source reading).
* **Reaeration rate passed to ammonia oxidation:** [`ch_watqual4.f90#L276`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L276) passes the reaeration rate into the ammonia oxidation term (from source reading).

</details>

### Changes from SWAT 2009

- The intended equations are unchanged.
- The SWAT 2009 input variables are now set in [nutrients.cha](../../../../introduction-1/channels/nutrients.cha/README.md):

| SWAT 2009 | SWAT+ column | Default |
| --- | --- | --- |
| RK2 (.swq) | [air_rt](../../../../introduction-1/channels/nutrients.cha/air_rt.md) | 50.0 |
| AI3 (.wwq) | [alg_o2_prod](../../../../introduction-1/channels/nutrients.cha/alg_o2_prod.md) | 1.60 |
| AI4 (.wwq) | [alg_o2_resp](../../../../introduction-1/channels/nutrients.cha/alg_o2_resp.md) | 2.0 |
| RHOQ (.wwq) | [alg_resp](../../../../introduction-1/channels/nutrients.cha/alg_resp.md) | 2.5 |
| RK1 (.swq) | [cbn_bod_co](../../../../introduction-1/channels/nutrients.cha/cbn_bod_co.md) | 1.71 |
| RK4 (.swq) | [ben_bod](../../../../introduction-1/channels/nutrients.cha/ben_bod.md) | 2.0 |
| AI5 (.wwq) | [o2_nh3n](../../../../introduction-1/channels/nutrients.cha/o2_nh3n.md) | 3.50 |
| AI6 (.wwq) | [o2_no2n](../../../../introduction-1/channels/nutrients.cha/o2_no2n.md) | 1.07 |

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.5, equations 7:3.5.1–7:3.5.2 and Table 7:3-5, pp. 483–484 and 487. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=511)
