# Inorganic/Soluble Phosphorus

The amount of soluble, inorganic phosphorus in the stream may be increased by the mineralization of organic phosphorus and diffusion of inorganic phosphorus from the streambed sediments. The soluble phosphorus concentration in the stream may be decreased by the uptake of inorganic P by algae. The change in soluble phosphorus for a given day is:

$$\Delta \text{solP}_{\text{str}} = \left( \beta_{P,4} \cdot \text{orgP}_{\text{str}} + \frac{\sigma_2}{1000 \cdot \text{depth}} - \alpha_2 \cdot \mu_a \cdot \text{algae} \right) \cdot TT \qquad \text{7:3.3.4}$$

where:

- $\Delta \text{solP}_{\text{str}}$ is the change in dissolved phosphorus concentration (mg P/L).
- $\beta_{P,4}$ is the rate constant for mineralization of organic phosphorus (day⁻¹ or hr⁻¹).
- $\text{orgP}_{\text{str}}$ is the organic phosphorus concentration at the beginning of the day (mg P/L).
- $\sigma_2$ is the sediment source rate for dissolved phosphorus (mg P/m²·day or mg P/m²·hr).
- $\text{depth}$ is the depth of water in the channel (m).
- $\alpha_2$ is the fraction of algal biomass that is phosphorus (mg P/mg alg).
- $\mu_a$ is the local growth rate of algae (day⁻¹ or hr⁻¹).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day (mg alg/L).
- $TT$ is the flow travel time in the reach segment (day or hr).

The mineralization rate is described under [Organic Phosphorus](organic-phosphorus.md), the growth rate under [Local Specific Growth Rate of Algae](../algae/algal-growth/local-specific-growth-rate-of-algae.md), and travel time under [Flow Rate and Velocity](../../water-routing/flow-rate-and-velocity.md).

The user defines the sediment source rate for dissolved phosphorus at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\sigma_2 = \sigma_{2,20} \cdot 1.074^{(T_{\text{water}} - 20)} \qquad \text{7:3.3.5}$$

where:

- $\sigma_2$ is the sediment source rate for dissolved phosphorus (mg P/m²·day or mg P/m²·hr).
- $\sigma_{2,20}$ is the source rate at 20 °C (mg P/m²·day or mg P/m²·hr).
- $T_{\text{water}}$ is the average water temperature (°C).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Change in dissolved phosphorus | 7:3.3.4 | Transformed; see known implementation issues below. |
| Sediment source rate | 7:3.3.5 | Direct. |

When inflow is greater than 10⁻⁶ m³/day and flow depth is greater than zero, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L321-L329) updates dissolved phosphorus. A result below 10⁻⁶ mg/L is set to zero.

[ch_watqual4.f90#L321-L329](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L321-L329)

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

The dissolved phosphorus update is the one rate equation in this routine that changes a concentration over the travel time. The [organic phosphorus](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L305-L314) value used for mineralization is the incoming one.

When [qual2e](../../../../introduction-1/basin-1/codes.bsn/qual2e.md) is `1`, the outgoing dissolved phosphorus is [replaced](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L214-L219) by the inflow load minus the share moved to organic phosphorus.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta \text{solP}_{\text{str}}$ | `(xx + yy - zz) * tday` | Added to the incoming concentration `ht3%solp` (mg P/L) |
| $\beta_{P,4}$ | `Theta(ch_nut(jnut)%bc4, thbc4, wtmp)` | [ptlp_solp](../../../../introduction-1/channels/nutrients.cha/ptlp_solp.md); 0.35 if not positive |
| $\text{orgP}_{\text{str}}$ | `ht3%sedp` | Incoming concentration (mg P/L) |
| $\sigma_2$, $\sigma_{2,20}$ | `Theta(ch_nut(jnut)%rs2, thrs2, wtmp)`, `ch_nut(jnut)%rs2` | [ben_disp](../../../../introduction-1/channels/nutrients.cha/ben_disp.md); 0.05 if not positive, then divided by the number of time steps per day |
| $\text{depth}$ | `sd_chd(jrch)%chd` | Bankfull depth (m) |
| $\alpha_2$ | `ch_nut(jnut)%ai2` | [alg_p](../../../../introduction-1/channels/nutrients.cha/alg_p.md) |
| $\mu_a$ | `Theta(gra, thgra, wtmp)` | Growth rate with temperature adjustment |
| $\text{algae}$ | `algin` | From incoming chlorophyll a |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |
| $TT$ | `tday` | Travel time in days, at most 1 |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Sediment release is 1000 times too large for the depth:** [`ch_watqual4.f90#L326`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L326) divides a rate in mg P/m²·day by a depth in meters without the division by 1000 (from source reading).
* **Depth can come from another channel:** The same line uses bankfull depth from the channel data record numbered like the channel, which can differ from the record assigned to it (from source reading).
* **Mineralized phosphorus is not removed:** The amount added here is not subtracted from organic phosphorus ([`ch_watqual4.f90#L305-L329`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L305-L329)) (from source reading).

</details>

### Changes from SWAT 2009

- The intended equations are unchanged.
- An optional setting can move dissolved phosphorus to organic phosphorus.
- The SWAT 2009 input variables are now set in [nutrients.cha](../../../../introduction-1/channels/nutrients.cha/README.md):

| SWAT 2009 | SWAT+ column | Default |
| --- | --- | --- |
| AI2 (.wwq) | [alg_p](../../../../introduction-1/channels/nutrients.cha/alg_p.md) | 0.015 |
| RHOQ (.wwq) | [alg_resp](../../../../introduction-1/channels/nutrients.cha/alg_resp.md) | 2.5 |
| BC4 (.swq) | [ptlp_solp](../../../../introduction-1/channels/nutrients.cha/ptlp_solp.md) | 0.35 |
| RS5 (.swq) | [ptlp_stl](../../../../introduction-1/channels/nutrients.cha/ptlp_stl.md) | 0.05 |
| RS2 (.swq) | [ben_disp](../../../../introduction-1/channels/nutrients.cha/ben_disp.md) | 0.05 |

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.3.2, equations 7:3.3.4–7:3.3.5 and Table 7:3-3, pp. 480–481. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=508)
