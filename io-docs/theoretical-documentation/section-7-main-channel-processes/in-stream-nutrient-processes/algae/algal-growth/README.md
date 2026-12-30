# Algal Growth

Growth and decay of algae/chlorophyll $a$ is calculated as a function of the growth rate, the respiration rate, the settling rate and the amount of algae present in the stream. The change in algal biomass for a given day is:

$$
\Delta \text{algae} = \left( (\mu_a \cdot \text{algae}) - (\rho_a \cdot \text{algae}) - \left(\frac{\sigma_1}{\text{depth}} \cdot \text{algae}\right) \right) \cdot TT \qquad \text{7:3.1.2}
$$

where:

- $\Delta \text{algae}$ is the change in algal biomass concentration (mg alg/L).
- $\mu_a$ is the local specific growth rate of algae (day⁻¹ or hr⁻¹).
- $\rho_a$ is the local respiration or death rate of algae (day⁻¹ or hr⁻¹).
- $\sigma_1$ is the local settling rate for algae (m/day or m/hr).
- $\text{depth}$ is the depth of water in the channel (m).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day (mg alg/L).
- $TT$ is the flow travel time in the reach segment (day or hr).

Depth and travel time come from the [channel hydraulics](../../../water-routing/flow-rate-and-velocity.md). The three rates are described in:

- [Local Specific Growth Rate of Algae](local-specific-growth-rate-of-algae.md)
- [Local Respiration Rate of Algae](local-respiration-rate-of-algae.md)
- [Local Settling Rate of Algae](local-settling-rate-of-algae.md)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Change in algal biomass | 7:3.1.2 | Transformed. Written as calls to a time-step solver; see known implementation issues below. |

In [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90), net growth minus respiration rate `factk` is passed identically to two `wq_semianalyt` calls (`alg_m1` and `alg_m`):

[ch_watqual4.f90#L211-L216](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L211-L216)

```fortran
        factk = Theta(gra,thgra,wtmp) - Theta(ch_nut(jnut)%rhoq, thrho, wtmp)
        algcon = 1000. * ht3%chla / ch_nut(jnut)%ai0
        alg_m1 = wq_semianalyt (tday, rt_delt, 0., factk, algcon, algin)

        alg_m = wq_semianalyt (tday, rt_delt, 0., factk, algcon, algin)
        alg_m2 = alg_m - alg_m1
```

Then [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) applies `-alg_set` with source `alg_m` to compute `algcon_out`, applying a `[1.e-6, 5000.] mg/L` floor and cap:

[ch_watqual4.f90#L226-L229](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L226-L229)

```fortran
        algcon_out = wq_semianalyt (tday, rt_delt, alg_m, -alg_set, algcon, algin)

        if (algcon_out < 1.e-6) algcon_out = 0.
        if (algcon_out > 5000.) algcon_out = 5000.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta \text{algae}$ | `algcon_out - algin` | Calculated; zero unless a limit applies |
| $\mu_a$ | `Theta(gra,thgra,wtmp)` | [alg_grow](../../../../../introduction-1/channels/nutrients.cha/alg_grow.md) in `nutrients.cha`, with light and nutrient limits |
| $\rho_a$ | `Theta(ch_nut(jnut)%rhoq,thrho,wtmp)` | [alg_resp](../../../../../introduction-1/channels/nutrients.cha/alg_resp.md) |
| $\sigma_1$ | `Theta(ch_nut(jnut)%rs1,thrs1,wtmp)` | [alg_stl](../../../../../introduction-1/channels/nutrients.cha/alg_stl.md) |
| $\text{depth}$ | `rchdep` | Rating-curve depth (m) |
| $\text{algae}$ | `algin` | Incoming concentration (mg alg/L) |
| $TT$ | `tday` | Travel time in days, at most 1 |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Growth, respiration, and settling do not change algae:** The travel time never exceeds the time step, so [`wq_semianalyt.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the incoming biomass, which changes only when it is limited to the 10⁻⁶ to 5000 mg/L range (from source reading).

</details>

### Changes from SWAT 2009

- The intended equation is unchanged.

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.1.2, equation 7:3.1.2, p. 468. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=496)
