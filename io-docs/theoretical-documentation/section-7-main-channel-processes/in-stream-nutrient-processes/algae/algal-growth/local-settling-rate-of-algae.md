# Local Settling Rate of Algae

The local settling rate of algae represents the net removal of algae due to settling. The user defines the local settling rate of algae at $20\,^\circ\text{C}$. The settling rate is adjusted to the local water temperature using the relationship:

$$
\sigma_1 = \sigma_{1,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.1.16}
$$

where:

- $\sigma_1$ is the local settling rate of algae (m/day or m/hr).
- $\sigma_{1,20}$ is the local algal settling rate at 20 °C (m/day or m/hr).
- $T_{\text{water}}$ is the average water temperature for the day or hour (°C).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Settling rate | 7:3.1.16 | Direct, divided by water depth; see known implementation issues below. |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L223-L224)

```fortran
        alg_set = 0.
        if (rchdep > 0.001) alg_set = Theta (ch_nut(jnut)%rs1, thrs1, wtmp) / rchdep
```

The temperature coefficient `thrs1` is [1.024](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L37).

An entry of zero or less is [replaced with 1.0](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L92), and the value is then [divided by the number of time steps in a day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L111).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\sigma_{1,20}$ | `ch_nut(jnut)%rs1` | [alg_stl](../../../../../introduction-1/channels/nutrients.cha/alg_stl.md) in `nutrients.cha` (m/day) |
| $\sigma_1$ | `Theta(ch_nut(jnut)%rs1, thrs1, wtmp)` | Calculated |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Settling does not remove algae:** The result only enters the algal biomass calculation, where [`wq_semianalyt.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the incoming value (from source reading).

</details>

### Changes from SWAT 2009

- The temperature relation is unchanged.
- The algae inputs that SWAT 2009 listed in Table 7:3-1 are now in one file, `nutrients.cha`:

| SWAT 2009 variable | SWAT+ entry in `nutrients.cha` | Value used if the entry is zero or less |
| --- | --- | --- |
| AI0 | [chla\_alg](../../../../../introduction-1/channels/nutrients.cha/chla_alg.md) | 50 |
| IGROPT | [q2e\_alg](../../../../../introduction-1/channels/nutrients.cha/q2e_alg.md) | 2 |
| MUMAX | [alg\_grow](../../../../../introduction-1/channels/nutrients.cha/alg_grow.md) | 2.0 |
| K\_L | [lt\_co](../../../../../introduction-1/channels/nutrients.cha/lt_co.md) | 0.75 kJ/(m²·min) |
| TFACT | [slr\_act](../../../../../introduction-1/channels/nutrients.cha/slr_act.md) | 0.3 |
| LAMBDA0 | [lt\_nonalg](../../../../../introduction-1/channels/nutrients.cha/lt_nonalg.md) | 1.0 |
| LAMBDA1 | [alg\_shd\_l](../../../../../introduction-1/channels/nutrients.cha/alg_shd_l.md) | 0.03 |
| LAMBDA2 | [alg\_shd\_nl](../../../../../introduction-1/channels/nutrients.cha/alg_shd_nl.md) | 0.054 |
| K\_N | [const\_n](../../../../../introduction-1/channels/nutrients.cha/const_n.md) | 0.02 |
| K\_P | [const\_p](../../../../../introduction-1/channels/nutrients.cha/const_p.md) | 0.025 |
| RHOQ | [alg\_resp](../../../../../introduction-1/channels/nutrients.cha/alg_resp.md) | 2.5 |
| RS1 | [alg\_stl](../../../../../introduction-1/channels/nutrients.cha/alg_stl.md) | 1.0 |

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.1.2.3, equation 7:3.1.18 and Table 7:3-1, p. 474. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=502)
