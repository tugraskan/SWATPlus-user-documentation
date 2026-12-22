# Algal Growth

Growth and decay of algae/chlorophyll $a$ is calculated as a function of the growth rate, the respiration rate, the settling rate and the amount of algae present in the stream. The change in algal biomass for a given day is:

$$
\Delta \text{algae} = \left( (\mu_a \cdot \text{algae}) - (\rho_a \cdot \text{algae}) - \left(\frac{\sigma_1}{\text{depth}} \cdot \text{algae}\right) \right) \cdot TT \qquad \text{7:3.1.2}
$$

where:

- $\Delta \text{algae}$ is the change in algal biomass concentration ($\text{mg alg/L}$).
- $\mu_a$ is the local specific growth rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$).
- $\rho_a$ is the local respiration or death rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\sigma_1$ is the local settling rate for algae ($\text{m/day}$ or $\text{m/hr}$).
- $\text{depth}$ is the depth of water in the channel ($\text{m}$).
- $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$).

The calculation of depth and travel time are reviewed in Chapter 7:1.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.1.2 Algal biomass balance | $\Delta \text{algae} = \left( (\mu_a \cdot \text{algae}) - (\rho_a \cdot \text{algae}) - \left(\frac{\sigma_1}{\text{depth}} \cdot \text{algae}\right) \right) \cdot TT$ | **Modified**. The balance is split into two solver calls and limited to 0–5,000 mg/L. The solver returns the incoming concentration in every step, so the balance has no effect. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L211-L229) |

In [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90), net growth minus respiration rate `factk` is passed identically to two `wq_semianalyt` calls (`alg_m1` and `alg_m`), making `alg_m2 = alg_m - alg_m1` identically zero:

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L211-L216)

```fortran
        factk = Theta(gra,thgra,wtmp) - Theta(ch_nut(jnut)%rhoq, thrho, wtmp)
        algcon = 1000. * ht3%chla / ch_nut(jnut)%ai0
        alg_m1 = wq_semianalyt (tday, rt_delt, 0., factk, algcon, algin)

        alg_m = wq_semianalyt (tday, rt_delt, 0., factk, algcon, algin)
        alg_m2 = alg_m - alg_m1
```

Then [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) applies `-alg_set` with source `alg_m` to compute `algcon_out`, applying a `[1.e-6, 5000.] mg/L` floor and cap:

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L226-L229)

```fortran
        algcon_out = wq_semianalyt (tday, rt_delt, alg_m, -alg_set, algcon, algin)

        if (algcon_out < 1.e-6) algcon_out = 0.
        if (algcon_out > 5000.) algcon_out = 5000.
```

Because `tday <= rt_delt` always holds, all three `wq_semianalyt` calls return `algin`. The outgoing biomass changes only when the incoming value lies outside the limits.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Growth rate $\mu_a$ (1/day) | `Theta(gra, thgra, wtmp)` | [Local Specific Growth Rate of Algae](local-specific-growth-rate-of-algae.md) |
| Respiration rate $\rho_a$ (1/day) | `Theta(ch_nut(jnut)%rhoq, thrho, wtmp)` | [Local Respiration Rate of Algae](local-respiration-rate-of-algae.md) |
| Settling rate $\sigma_1$ (m/day) | `Theta(ch_nut(jnut)%rs1, thrs1, wtmp)` | [Local Settling Rate of Algae](local-settling-rate-of-algae.md) |
| Algal biomass $\text{algae}$ (mg/L) | `algin` | Converted from the incoming chlorophyll concentration |
| Change in biomass $\Delta\text{algae}$ (mg/L) | `algcon_out - algin` | Zero unless a limit applies |
| Depth $\text{depth}$ (m) | `rchdep` | Rating curve at the mean daily inflow rate |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |

### Changes from SWAT 2009

SWAT 2009 applied the net rate over the travel time in one step. SWAT+ uses a semi-analytical solver, first for growth and respiration and then for settling. The solver returns the incoming biomass when the travel time is one day or less, which is always the case.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.1.2, Eq. 7:3.1.2 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
