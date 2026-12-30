# Organic Nitrogen

The amount of organic nitrogen in the stream may be increased by the conversion of algal biomass nitrogen to organic nitrogen. Organic nitrogen concentration in the stream may be decreased by the conversion of organic nitrogen to ammonium or the settling of organic nitrogen with sediment. The change in organic nitrogen for a given day is:

$$\Delta \text{orgN}_{\text{str}} = \left( \alpha_1 \cdot \rho_a \cdot \text{algae} - \beta_{N,3} \cdot \text{orgN}_{\text{str}} - \sigma_4 \cdot \text{orgN}_{\text{str}} \right) \cdot TT \qquad \text{7:3.2.1}$$

where:

- $\Delta \text{orgN}_{\text{str}}$ is the change in organic nitrogen concentration (mg N/L).
- $\alpha_1$ is the user-defined fraction of algal biomass that is nitrogen (mg N/mg alg).
- $\rho_a$ is the local respiration or death rate of algae (day⁻¹ or hr⁻¹).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day (mg alg/L).
- $\beta_{N,3}$ is the rate constant for hydrolysis of organic nitrogen to ammonia (day⁻¹ or hr⁻¹).
- $\text{orgN}_{\text{str}}$ is the organic nitrogen concentration at the beginning of the day (mg N/L).
- $\sigma_4$ is the rate coefficient for organic nitrogen settling (day⁻¹ or hr⁻¹).
- $TT$ is the flow travel time in the reach segment (day or hr).

The algal respiration rate is described under [Local Respiration Rate of Algae](../algae/algal-growth/local-respiration-rate-of-algae.md), and travel time under [Flow Rate and Velocity](../../water-routing/flow-rate-and-velocity.md).

The user defines the local rate constant for hydrolysis of organic nitrogen to ammonium at $20\,^\circ\text{C}$, which is adjusted to local water temperature:

$$\beta_{N,3} = \beta_{N,3,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.2.2}$$

where:

- $\beta_{N,3}$ is the local rate constant for hydrolysis of organic nitrogen (day⁻¹ or hr⁻¹).
- $\beta_{N,3,20}$ is the rate constant at 20 °C (day⁻¹ or hr⁻¹).
- $T_{\text{water}}$ is the average water temperature (°C).

The user defines the rate coefficient for organic nitrogen settling at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\sigma_4 = \sigma_{4,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.2.3}$$

where:

- $\sigma_4$ is the local settling rate for organic nitrogen (day⁻¹ or hr⁻¹).
- $\sigma_{4,20}$ is the settling rate at 20 °C (day⁻¹ or hr⁻¹).
- $T_{\text{water}}$ is the average water temperature (°C).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Change in organic nitrogen | 7:3.2.1 | Transformed. The algal source is omitted; see known implementation issues below. |
| Hydrolysis rate | 7:3.2.2 | Transformed. The adjusted rate is doubled. |
| Settling rate | 7:3.2.3 | Transformed. The adjusted value is divided by water depth. |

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

When [qual2e](../../../../introduction-1/basin-1/codes.bsn/qual2e.md) is `1`, the outgoing organic nitrogen is [replaced](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L205-L212) by the inflow load plus the share moved from nitrate.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta \text{orgN}_{\text{str}}$, $\text{orgN}_{\text{str}}$ | `ht3%orgn` | Incoming concentration (mg N/L) |
| $\alpha_1$ | `ch_nut(jnut)%ai1` | [alg_n](../../../../introduction-1/channels/nutrients.cha/alg_n.md) in `nutrients.cha`; not used for organic nitrogen |
| $\rho_a$, $\text{algae}$ | No code value here | The algal source is omitted |
| $\beta_{N,3}$, $\beta_{N,3,20}$ | `bc3_k`, `ch_nut(jnut)%bc3` | [ptln_nh3n](../../../../introduction-1/channels/nutrients.cha/ptln_nh3n.md); 0.21 if not positive |
| $\sigma_4$, $\sigma_{4,20}$ | `rs4_k`, `ch_nut(jnut)%rs4` | [ptln_stl](../../../../introduction-1/channels/nutrients.cha/ptln_stl.md); 0.05 if not positive |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |
| $TT$ | `tday` | Travel time in days, at most 1 |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Reaction step returns its input:** The travel time never exceeds the time step, so [`wq_semianalyt.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the starting value and neither hydrolysis nor settling changes organic nitrogen (from source reading).
* **Settling rate is divided by depth:** [`ch_watqual4.f90#L259`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L259) divides a rate per day by the flow depth; this has no effect while the solver returns its input (from source reading).

</details>

### Changes from SWAT 2009

- The intended equations are unchanged.
- An optional setting can add organic nitrogen moved from nitrate.

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.2.1, equations 7:3.2.1–7:3.2.3, pp. 475–476. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=503)
