# Nitrite

The amount of nitrite ($\text{NO}_{2}^-$) in the stream will be increased by the conversion of $\text{NH}_{4}^+$ to $\text{NO}_{2}^-$ and decreased by the conversion of $\text{NO}_{2}^-$ to $\text{NO}_{3}^-$. The conversion of $\text{NO}_{2}^-$ to $\text{NO}_{3}^-$ occurs more rapidly than the conversion of $\text{NH}_{4}^+$ to $\text{NO}_{2}^-$, so the amount of nitrite present in the stream is usually very small. The change in nitrite for a given day is:

$$\Delta \text{NO2}_{\text{str}} = \left( \beta_{N,1} \cdot \text{NH4}_{\text{str}} - \beta_{N,2} \cdot \text{NO2}_{\text{str}} \right) \cdot TT \qquad \text{7:3.2.8}$$

where:

- $\Delta \text{NO2}_{\text{str}}$ is the change in nitrite concentration (mg N/L).
- $\beta_{N,1}$ is the rate constant for biological oxidation of ammonia nitrogen (day⁻¹ or hr⁻¹).
- $\text{NH4}_{\text{str}}$ is the ammonium concentration at the beginning of the day (mg N/L).
- $\beta_{N,2}$ is the rate constant for biological oxidation of nitrite to nitrate (day⁻¹ or hr⁻¹).
- $\text{NO2}_{\text{str}}$ is the nitrite concentration at the beginning of the day (mg N/L).
- $TT$ is the flow travel time in the reach segment (day or hr).

The ammonia oxidation rate is described under [Ammonium](ammonium.md), and travel time under [Flow Rate and Velocity](../../water-routing/flow-rate-and-velocity.md).

The rate constant for biological oxidation of nitrite to nitrate varies as a function of in-stream oxygen concentration and temperature:

$$\beta_{N,2} = \beta_{N,2,20} \cdot (1 - \exp[-0.6 \cdot Ox_{\text{str}}]) \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.2.9}$$

where:

- $\beta_{N,2}$ is the rate constant for biological oxidation of nitrite to nitrate (day⁻¹ or hr⁻¹).
- $\beta_{N,2,20}$ is the rate constant at 20 °C (day⁻¹ or hr⁻¹).
- $Ox_{\text{str}}$ is the dissolved oxygen concentration in the stream (mg O₂/L).
- $T_{\text{water}}$ is the average water temperature (°C).

The factor $(1 - \exp[-0.6 \cdot Ox_{\text{str}}])$ inhibits nitrification at low dissolved oxygen concentrations.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Change in nitrite | 7:3.2.8 | Transformed; see known implementation issues below. |
| Nitrite oxidation rate | 7:3.2.9 | Transformed; see known implementation issues below. |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates `bc2_k` and computes `bc1_m` using the preceding `factk = -rk2_k`:

[ch_watqual4.f90#L275-L277](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L275-L277)

```fortran
        bc2_k = -Theta (ch_nut(jnut)%bc2, thbc2, wtmp)
        bc1_m = wq_k2m (tday, rt_delt, factk, ht3%nh3, ammoin)
        bc2_m = wq_k2m (tday, rt_delt, bc2_k, ht3%no2, ht3%no2)
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) then sets `factm = -bc1_m + bc2_m` and updates `ht3%no2` with `wq_semianalyt` (`prock = 0.`):

[ch_watqual4.f90#L291-L293](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L291-L293)

```fortran
        factm = -bc1_m + bc2_m
        ht3%no2 = wq_semianalyt (tday, rt_delt, factm, 0., ht3%no2, ht3%no2)
        if (ht3%no2 < 1.e-6) ht3%no2 = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta \text{NO2}_{\text{str}}$, $\text{NO2}_{\text{str}}$ | `ht3%no2` | Incoming concentration (mg N/L) |
| $\beta_{N,1}$, $\text{NH4}_{\text{str}}$ | `bc1_m` | Zero in the current calculations |
| $\beta_{N,2}$ | `bc2_k` | See known implementation issues below |
| $\beta_{N,2,20}$ | `ch_nut(jnut)%bc2` | [no2n_no3n](../../../../introduction-1/channels/nutrients.cha/no2n_no3n.md) in `nutrients.cha`; 1.1 if not positive |
| $Ox_{\text{str}}$ | `ht3%dox` | Incoming concentration; not used for this rate |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |
| $TT$ | `tday` | Travel time in days, at most 1 |

The rate is [divided by the number of time steps in a day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L121) when read.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Reaction step returns its input:** The travel time never exceeds the time step, so [`wq_semianalyt.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the starting value and nitrite does not change (from source reading).
* **Low-oxygen factor is left out:** The nitrite oxidation rate does not use it ([`ch_watqual4.f90#L153`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L153)) (from source reading).
* **Wrong rate passed for ammonia oxidation:** [`ch_watqual4.f90#L276`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L276) passes the reaeration rate where the ammonia oxidation rate belongs (from source reading).

</details>

### Changes from SWAT 2009

- The intended equations are unchanged.

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.2.3, equations 7:3.2.8–7:3.2.9, pp. 477–478. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=505)
