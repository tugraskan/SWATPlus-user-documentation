# Organic Phosphorus

The amount of organic phosphorus in the stream may be increased by the conversion of algal biomass phosphorus to organic phosphorus. Organic phosphorus concentration in the stream may be decreased by the conversion of organic phosphorus to soluble inorganic phosphorus or the settling of organic phosphorus with sediment. The change in organic phosphorus for a given day is:

$$\Delta \text{orgP}_{\text{str}} = \left( \alpha_2 \cdot \rho_a \cdot \text{algae} - \beta_{P,4} \cdot \text{orgP}_{\text{str}} - \sigma_5 \cdot \text{orgP}_{\text{str}} \right) \cdot TT \qquad \text{7:3.3.1}$$

where:

- $\Delta \text{orgP}_{\text{str}}$ is the change in organic phosphorus concentration (mg P/L).
- $\alpha_2$ is the user-defined fraction of algal biomass that is phosphorus (mg P/mg alg).
- $\rho_a$ is the local respiration or death rate of algae (day⁻¹ or hr⁻¹).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day (mg alg/L).
- $\beta_{P,4}$ is the rate constant for mineralization of organic phosphorus (day⁻¹ or hr⁻¹).
- $\text{orgP}_{\text{str}}$ is the organic phosphorus concentration at the beginning of the day (mg P/L).
- $\sigma_5$ is the rate coefficient for organic phosphorus settling (day⁻¹ or hr⁻¹).
- $TT$ is the flow travel time in the reach segment (day or hr).

The algal respiration rate is described under [Local Respiration Rate of Algae](../algae/algal-growth/local-respiration-rate-of-algae.md), and travel time under [Flow Rate and Velocity](../../water-routing/flow-rate-and-velocity.md).

The user defines the local rate constant for mineralization of organic phosphorus at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\beta_{P,4} = \beta_{P,4,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.3.2}$$

where:

- $\beta_{P,4}$ is the local rate constant for organic phosphorus mineralization (day⁻¹ or hr⁻¹).
- $\beta_{P,4,20}$ is the rate constant at 20 °C (day⁻¹ or hr⁻¹).
- $T_{\text{water}}$ is the average water temperature (°C).

The user defines the rate coefficient for organic phosphorus settling at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\sigma_5 = \sigma_{5,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.3.3}$$

where:

- $\sigma_5$ is the local settling rate for organic phosphorus (day⁻¹ or hr⁻¹).
- $\sigma_{5,20}$ is the settling rate at 20 °C (day⁻¹ or hr⁻¹).
- $T_{\text{water}}$ is the average water temperature (°C).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Change in organic phosphorus | 7:3.3.1 | Transformed. The algal source is omitted; see known implementation issues below. |
| Mineralization rate | 7:3.3.2 | Direct. |
| Settling rate | 7:3.3.3 | Transformed. The adjusted value is divided by water depth. |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates temperature-adjusted `bc4_k` and `rs5_k` (divided by `rchdep` when `rchdep > 0.001` m), passes `factm = bc4_m` (without algal respiration organic P gain) and `factk = -rs5_k` to `wq_semianalyt`, setting a result below 10⁻⁶ to zero:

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

When [qual2e](../../../../introduction-1/basin-1/codes.bsn/qual2e.md) is `1`, the outgoing organic phosphorus is [replaced](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L214-L219) by the inflow load plus the share moved from dissolved phosphorus.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta \text{orgP}_{\text{str}}$, $\text{orgP}_{\text{str}}$ | `ht3%sedp` | Incoming concentration (mg P/L) |
| $\alpha_2$ | `ch_nut(jnut)%ai2` | [alg_p](../../../../introduction-1/channels/nutrients.cha/alg_p.md) in `nutrients.cha`; not used for organic phosphorus |
| $\rho_a$, $\text{algae}$ | No code value here | The algal source is omitted |
| $\beta_{P,4}$, $\beta_{P,4,20}$ | `bc4_k`, `ch_nut(jnut)%bc4` | [ptlp_solp](../../../../introduction-1/channels/nutrients.cha/ptlp_solp.md); 0.35 if not positive |
| $\sigma_5$, $\sigma_{5,20}$ | `rs5_k`, `ch_nut(jnut)%rs5` | [ptlp_stl](../../../../introduction-1/channels/nutrients.cha/ptlp_stl.md); 0.05 if not positive |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |
| $TT$ | `tday` | Travel time in days, at most 1 |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Reaction step returns its input:** The travel time never exceeds the time step, so [`wq_semianalyt.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the starting value and neither mineralization nor settling changes organic phosphorus (from source reading).
* **Mineralized phosphorus is counted twice:** The mineralized amount is [added to dissolved phosphorus](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L325-L328) but not removed from organic phosphorus (from source reading).
* **Settling rate is divided by depth:** [`ch_watqual4.f90#L308`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L308) divides a rate per day by the flow depth; this has no effect while the solver returns its input (from source reading).

</details>

### Changes from SWAT 2009

- The intended equations are unchanged.
- An optional setting can add organic phosphorus moved from dissolved phosphorus.

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.3.1, equations 7:3.3.1–7:3.3.3, pp. 479–480. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=507)
