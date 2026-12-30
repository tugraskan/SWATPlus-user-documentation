# Ammonium

The amount of ammonium ($\text{NH}_{4}^+$) in the stream may be increased by the mineralization of organic nitrogen and diffusion of ammonium from the streambed sediments. The ammonium concentration in the stream may be decreased by the conversion of $\text{NH}_{4}^+$ to $\text{NO}_{2}^-$ or the uptake of $\text{NH}_{4}^+$ by algae. The change in ammonium for a given day is:

$$\Delta \text{NH4}_{\text{str}} = \left( \beta_{N,3} \cdot \text{orgN}_{\text{str}} - \beta_{N,1} \cdot \text{NH4}_{\text{str}} + \frac{\sigma_3}{1000 \cdot \text{depth}} - fr_{\text{NH4}} \cdot \alpha_1 \cdot \mu_a \cdot \text{algae} \right) \cdot TT \qquad \text{7:3.2.4}$$

where:

- $\Delta \text{NH4}_{\text{str}}$ is the change in ammonium concentration (mg N/L).
- $\beta_{N,3}$ is the rate constant for hydrolysis of organic nitrogen to ammonia (day⁻¹ or hr⁻¹).
- $\text{orgN}_{\text{str}}$ is the organic nitrogen concentration at the beginning of the day (mg N/L).
- $\beta_{N,1}$ is the rate constant for biological oxidation of ammonia nitrogen (day⁻¹ or hr⁻¹).
- $\text{NH4}_{\text{str}}$ is the ammonium concentration at the beginning of the day (mg N/L).
- $\sigma_3$ is the sediment source rate for ammonium (mg N/(m²·day) or mg N/(m²·hr)).
- $\text{depth}$ is the depth of water in the channel (m).
- $fr_{\text{NH4}}$ is the fraction of algal nitrogen uptake from the ammonium pool.
- $\alpha_1$ is the fraction of algal biomass that is nitrogen (mg N/mg alg).
- $\mu_a$ is the local growth rate of algae (day⁻¹ or hr⁻¹).
- $\text{algae}$ is the algal biomass concentration at the beginning of the day (mg alg/L).
- $TT$ is the flow travel time in the reach segment (day or hr).

The hydrolysis rate is described under [Organic Nitrogen](organic-nitrogen.md), the algal growth rate under [Local Specific Growth Rate of Algae](../algae/algal-growth/local-specific-growth-rate-of-algae.md), and depth and travel time under [Flow Rate and Velocity](../../water-routing/flow-rate-and-velocity.md).

The rate constant for biological oxidation of ammonia nitrogen varies as a function of in-stream oxygen concentration and temperature:

$$\beta_{N,1} = \beta_{N,1,20} \cdot (1 - \exp[-0.6 \cdot Ox_{\text{str}}]) \cdot 1.083^{(T_{\text{water}} - 20)} \qquad \text{7:3.2.5}$$

where:

- $\beta_{N,1}$ is the rate constant for biological oxidation of ammonia nitrogen (day⁻¹ or hr⁻¹).
- $\beta_{N,1,20}$ is the rate constant at 20 °C (day⁻¹ or hr⁻¹).
- $Ox_{\text{str}}$ is the dissolved oxygen concentration in the stream (mg O₂/L).
- $T_{\text{water}}$ is the average water temperature (°C).

The factor $(1 - \exp[-0.6 \cdot Ox_{\text{str}}])$ inhibits nitrification at low dissolved oxygen concentrations.

The user defines the benthos source rate for ammonium at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\sigma_3 = \sigma_{3,20} \cdot 1.074^{(T_{\text{water}} - 20)} \qquad \text{7:3.2.6}$$

where:

- $\sigma_3$ is the sediment source rate for ammonium (mg N/(m²·day) or mg N/(m²·hr)).
- $\sigma_{3,20}$ is the sediment source rate at 20 °C, in the same units.
- $T_{\text{water}}$ is the average water temperature (°C).

The fraction of algal nitrogen uptake from the ammonium pool is calculated:

$$fr_{\text{NH4}} = \frac{f_{\text{NH4}} \cdot \text{NH4}_{\text{str}}}{f_{\text{NH4}} \cdot \text{NH4}_{\text{str}} + (1 - f_{\text{NH4}}) \cdot \text{NO3}_{\text{str}}} \qquad \text{7:3.2.7}$$

where:

- $fr_{\text{NH4}}$ is the fraction of algal nitrogen uptake from the ammonium pool.
- $f_{\text{NH4}}$ is the preference factor for ammonia nitrogen.
- $\text{NH4}_{\text{str}}$ is the ammonium concentration (mg N/L).
- $\text{NO3}_{\text{str}}$ is the nitrate concentration (mg N/L).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Change in ammonium | 7:3.2.4 | Transformed; see known implementation issues below. |
| Nitrification rate | 7:3.2.5 | Partly evaluated; see known implementation issues below. |
| Sediment source rate | 7:3.2.6 | Transformed; see known implementation issues below. |
| Algal uptake fraction | 7:3.2.7 | Evaluated; see known implementation issues below. |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) injects temperature-adjusted benthic ammonium load `rs3_s` directly into `ammoin` (`mg N/L`):

[ch_watqual4.f90#L117](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L117)

```fortran
      rs3_s =  Theta(ch_nut(jnut)%rs3,thrs3,wtmp) * ben_area    !ch_hyd(jhyd)%l *ch_hyd(jhyd)%w * rt_delt
```

[ch_watqual4.f90#L134](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L134)

```fortran
        ammoin = ht3%nh3 + rs3_s / (ht1%flo * 1000.)
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) clamps `ht3%dox` to `[0.001, 30.]` and computes nitrification inhibition `cordo` (Equation 7:3.2.5):

[ch_watqual4.f90#L151-L153](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L151-L153)

```fortran
        if (ht3%dox < 0.001) ht3%dox = 0.001
        if (ht3%dox > 30.) ht3%dox = 30.
        cordo = 1.0 - Exp(-0.6 * ht3%dox)
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) computes `f1` (Equation 7:3.2.7 with `+ 1.e-6` denominator floor) and algal uptake `alg_nh4_m`:

[ch_watqual4.f90#L218-L219](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L218-L219)

```fortran
        f1 = ch_nut(jnut)%p_n * ht3%nh3 / (ch_nut(jnut)%p_n * ht3%nh3 +       &
                          (1. - ch_nut(jnut)%p_n) * ht3%no3 + 1.e-6)
```

[ch_watqual4.f90#L221](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L221)

```fortran
        alg_nh4_m = -alg_m * f1 * ch_nut(jnut)%ai1
```

Finally, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) assigns `factk = -bc1_k` and `factm = bc1_m - bc3_m`:

[ch_watqual4.f90#L285-L288](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L285-L288)

```fortran
        factk = -bc1_k
        factm = bc1_m - bc3_m
        ht3%nh3 = wq_semianalyt (tday, rt_delt, factm, 0., ht3%nh3, ammoin)
        if (ht3%nh3 < 1.e-6) ht3%nh3 = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta \text{NH4}_{\text{str}}$, $\text{NH4}_{\text{str}}$ | `ht3%nh3` | Incoming concentration (mg N/L) |
| $\beta_{N,3}$, $\text{orgN}_{\text{str}}$ | `bc3_m` | Zero in the current calculations |
| $\beta_{N,1}$, $\beta_{N,1,20}$ | `bc1_k`, `ch_nut(jnut)%bc1` | [nh3n_no2n](../../../../introduction-1/channels/nutrients.cha/nh3n_no2n.md) in `nutrients.cha`; 0.55 if not positive |
| $Ox_{\text{str}}$ | `ht3%dox` | Incoming concentration |
| $\sigma_3$, $\sigma_{3,20}$ | `rs3_s`, `ch_nut(jnut)%rs3` | [ben_nh3n](../../../../introduction-1/channels/nutrients.cha/ben_nh3n.md); 0.5 if not positive |
| $\text{depth}$ | Not used | The source is divided by the inflow volume |
| $fr_{\text{NH4}}$, $f_{\text{NH4}}$ | `f1`, `ch_nut(jnut)%p_n` | [nh3_pref](../../../../introduction-1/channels/nutrients.cha/nh3_pref.md); 0.5 if not positive |
| $\text{NO3}_{\text{str}}$ | `ht3%no3` | Incoming concentration |
| $\alpha_1$ | `ch_nut(jnut)%ai1` | [alg_n](../../../../introduction-1/channels/nutrients.cha/alg_n.md) |
| $\mu_a$, $\text{algae}$ | `alg_nh4_m` | Used only in the unapplied uptake |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |
| $TT$ | `tday` | Travel time in days, at most 1 |

The rates are [divided by the number of time steps in a day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L113-L122) when read.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Only the sediment source changes ammonium:** The travel time never exceeds the time step, so [`wq_semianalyt.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the incoming value with the sediment source added; hydrolysis and nitrification do not change it (from source reading).
* **Sediment source area mixes units:** [`sd_channel_control3.f90#L196`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L196) multiplies channel width in meters by length in kilometers, so the added ammonium is about 1000 times too small (from source reading).
* **Low-oxygen factor is not applied:** [`ch_watqual4.f90#L153`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L153) calculates it but neither nitrification rate uses it (from source reading).
* **Algal uptake is not applied:** The uptake is calculated in [`ch_watqual4.f90#L218-L221`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L218-L221) but left out of the update (from source reading).

</details>

### Changes from SWAT 2009

- The intended equations are unchanged.

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.2.2, equations 7:3.2.4–7:3.2.7, pp. 476–477. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=504)
