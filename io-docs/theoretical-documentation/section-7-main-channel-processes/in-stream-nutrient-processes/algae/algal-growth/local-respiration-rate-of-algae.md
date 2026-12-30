# Local Respiration Rate of Algae

The local respiration or death rate of algae represents the net effect of three processes: the endogenous respiration of algae, the conversion of algal phosphorus to organic phosphorus, and the conversion of algal nitrogen to organic nitrogen. The user defines the local respiration rate of algae at $20\,^\circ\text{C}$. The respiration rate is adjusted to the local water temperature using the relationship:

$$
\rho_a = \rho_{a,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.1.17}
$$

where:

- $\rho_a$ is the local respiration rate of algae (day⁻¹ or hr⁻¹).
- $\rho_{a,20}$ is the local algal respiration rate at 20 °C (day⁻¹ or hr⁻¹).
- $T_{\text{water}}$ is the average water temperature for the day or hour (°C).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Respiration rate | 7:3.1.17 | Direct; see known implementation issues below. |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L211)

```fortran
        factk = Theta(gra,thgra,wtmp) - Theta(ch_nut(jnut)%rhoq, thrho, wtmp)
```

The temperature coefficient `thrho` is [1.047](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L36).

An entry of zero or less is [replaced with 2.5](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L72), and the value is then [divided by the number of time steps in a day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L88).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\rho_{a,20}$ | `ch_nut(jnut)%rhoq` | [alg_resp](../../../../../introduction-1/channels/nutrients.cha/alg_resp.md) in `nutrients.cha` (1/day) |
| $\rho_a$ | `Theta(ch_nut(jnut)%rhoq, thrho, wtmp)` | Calculated |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Respiration has no effect:** The rate only enters the algal biomass calculation, where [`wq_semianalyt.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the incoming value, so it changes neither algae, organic nitrogen or phosphorus, nor dissolved oxygen (from source reading).

</details>

### Changes from SWAT 2009

- The temperature relation is unchanged.

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.1.2.2, equation 7:3.1.17, p. 474. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=502)
