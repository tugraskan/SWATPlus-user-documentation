# Nitrate

The amount of nitrate ($\text{NO}_{3}^-$) in the stream may be increased by the oxidation of $\text{NO}_{2}^-$. The nitrate concentration in the stream may be decreased by the uptake of $\text{NO}_{3}^-$ by algae. The change in nitrate for a given day is:

$$\Delta \text{NO3}_{\text{str}} = \left( \beta_{N,2} \cdot \text{NO2}_{\text{str}} - (1 - fr_{\text{NH4}}) \cdot \alpha_1 \cdot \mu_a \cdot \text{algae} \right) \cdot TT \qquad \text{7:3.2.10}$$

where:

- $\Delta \text{NO3}_{\text{str}}$ is the change in nitrate concentration (mg N/L).
- $\beta_{N,2}$ is the rate constant for biological oxidation of nitrite to nitrate (day⁻¹ or hr⁻¹).
- $\text{NO2}_{\text{str}}$ is the nitrite concentration at the beginning of the day (mg N/L).
- $fr_{\text{NH4}}$ is the fraction of algal nitrogen uptake from the ammonium pool.
- $\alpha_1$ is the fraction of algal biomass that is nitrogen (mg N/mg alg).
- $\mu_a$ is the local growth rate of algae (day⁻¹ or hr⁻¹).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day (mg alg/L).
- $TT$ is the flow travel time in the reach segment (day or hr).

The nitrite oxidation rate is described under [Nitrite](nitrite.md), the uptake fraction under [Ammonium](ammonium.md), the algal growth rate under [Local Specific Growth Rate of Algae](../algae/algal-growth/local-specific-growth-rate-of-algae.md), and travel time under [Flow Rate and Velocity](../../water-routing/flow-rate-and-velocity.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Change in nitrate | 7:3.2.10 | Transformed; see known implementation issues below. |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates algal nitrate uptake `alg_no3_m` and sets `factm` to `-bc2_m` in [ch_watqual4](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90):

[ch_watqual4.f90#L220](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L220)

```fortran
        alg_no3_m = -alg_m * (1. - f1) * ch_nut(jnut)%ai1
```

[ch_watqual4.f90#L296-L300](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L296-L300)

```fortran
        factk = 0.
        factm = -bc2_m

        ht3%no3 = wq_semianalyt (tday, rt_delt, factm, 0., ht3%no3, ht3%no3)
        if (ht3%no3 < 1.e-6) ht3%no3 = 0.
```

When [qual2e](../../../../introduction-1/basin-1/codes.bsn/qual2e.md) is `1`, the outgoing nitrate is [replaced](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L205-L212) by the inflow load less the share moved into organic nitrogen.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta \text{NO3}_{\text{str}}$ | `ht3%no3` | Incoming concentration (mg N/L) |
| $\beta_{N,2}$, $\text{NO2}_{\text{str}}$ | `bc2_m` | Zero in the current calculations |
| $fr_{\text{NH4}}$ | `f1` | Calculated |
| $\alpha_1$ | `ch_nut(jnut)%ai1` | [alg_n](../../../../introduction-1/channels/nutrients.cha/alg_n.md) in `nutrients.cha` |
| $\mu_a$, $\text{algae}$ | `alg_no3_m` | Used only in the unapplied uptake |
| $TT$ | `tday` | Travel time in days, at most 1 |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Reaction step returns its input:** The travel time never exceeds the time step, so [`wq_semianalyt.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the starting value and nitrate does not change through oxidation of nitrite (from source reading).
* **Algal uptake is not applied:** The uptake is calculated in [`ch_watqual4.f90#L218-L221`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L218-L221) but left out of the update (from source reading).
* **Optional transfer follows the organic load:** With `qual2e = 1`, [`sd_channel_control3.f90#L207-L212`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L207-L212) works out the nitrate moved from the incoming organic nitrogen, so nothing moves when no organic nitrogen arrives (from source reading).

</details>

### Changes from SWAT 2009

- The intended equation is unchanged.
- An optional setting can move nitrate into organic nitrogen.
- The nitrogen inputs that SWAT 2009 listed in Table 7:3-2 are now in one file, `nutrients.cha`:

| SWAT 2009 variable | SWAT+ entry in `nutrients.cha` | Value used if the entry is zero or less |
| --- | --- | --- |
| AI1 | [alg\_n](../../../../introduction-1/channels/nutrients.cha/alg_n.md) | 0.08 |
| RHOQ | [alg\_resp](../../../../introduction-1/channels/nutrients.cha/alg_resp.md) | 2.5 |
| BC3 | [ptln\_nh3n](../../../../introduction-1/channels/nutrients.cha/ptln_nh3n.md) | 0.21 |
| RS4 | [ptln\_stl](../../../../introduction-1/channels/nutrients.cha/ptln_stl.md) | 0.05 |
| BC1 | [nh3n\_no2n](../../../../introduction-1/channels/nutrients.cha/nh3n_no2n.md) | 0.55 |
| RS3 | [ben\_nh3n](../../../../introduction-1/channels/nutrients.cha/ben_nh3n.md) | 0.5 |
| P\_N | [nh3\_pref](../../../../introduction-1/channels/nutrients.cha/nh3_pref.md) | 0.5 |
| BC2 | [no2n\_no3n](../../../../introduction-1/channels/nutrients.cha/no2n_no3n.md) | 1.1 |

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.2.4, equation 7:3.2.10 and Table 7:3-2, pp. 478–479. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=506)
