# Solid-Liquid Partitioning

As in the water layer, pesticides in the sediment layer partition into particulate and dissolved forms. The concentration of solid particles in the sediment layer is:

$$conc_{\text{sed}}^* = \frac{M_{\text{sed}}}{V_{\text{tot}}} \qquad \text{8:4.2.1}$$

where $conc_{\text{sed}}^*$ is the solid concentration in the sediment layer ($\text{g/m}^3$), $M_{\text{sed}}$ is solid particle mass ($\text{g}$), and $V_{\text{tot}}$ is total sediment-layer volume ($\text{m}^3$). Porosity $\phi$ and solid fraction $(1 - \phi)$ are defined as:

$$\phi = \frac{V_{\text{wtr}}}{V_{\text{tot}}}, \qquad 1 - \phi = \frac{V_{\text{sed}}}{V_{\text{tot}}} \qquad \text{8:4.2.2–8:4.2.3}$$

and particle density $\rho_s$ is:

$$\rho_s = \frac{M_{\text{sed}}}{V_{\text{sed}}} \qquad \text{8:4.2.4}$$

so that:

$$conc_{\text{sed}}^* = (1 - \phi) \cdot \rho_s \qquad \text{8:4.2.5}$$

Typical values for fine-grained sediments are $\phi = 0.8\text{--}0.95$ and $\rho_s = 2.4\text{--}2.7 \cdot 10^6\,\text{g/m}^3$ (Chapra, 1997). The dissolved and particulate fractions in sediment are:

$$F_{d,\text{sed}} = \frac{1}{\phi + (1 - \phi) \cdot \rho_s \cdot K_d} \qquad \text{8:4.2.6}$$

$$F_{p,\text{sed}} = 1 - F_{d,\text{sed}} \qquad \text{8:4.2.7}$$

where $F_{d,\text{sed}}$ and $F_{p,\text{sed}}$ are the dissolved and particulate pesticide fractions in sediment, and $K_d$ is the partition coefficient ($\text{m}^3\text{/g}$).

### Source Code Implementation

**Classification: Implemented with modifications (`res_pest` computes porosity-based `fd2` from `sediment.res` bulk density `bd`, then immediately overwrites `fd2` with the hardcoded Chapra defaults `1. / (0.8 + 0.026 * kd)` representing $\phi = 0.8$, $\rho_s = 2.6$, and $1\%$-carbon porosity scaling).**

[res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) evaluates `bd / (1 - bd / 2.65)` and `fd2` on lines `63–66`, then overwrites `fd2` and `fp2` with fixed constants on lines `68–70`:

[res_pest.f90#L61-L70](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L61-L70)

```fortran
        !! assume; fraction organic = 1%;\; por=0.8; density=2.6 t/m^3
        !! benthic layer --> kg sed/L water = t/m3 = bd (t sed/m3 total) / por --> por*total gives volume of water
        sedmass_watervol = res_sed(jsed)%bd / (1. - res_sed(jsed)%bd / 2.65)
        fd2 = 1. / (1. + kd * sedmass_watervol)
        fd2 = amin1 (1., fd2)
        fp2 = 1. - fd2

        fd2 = 1. / (.8 + .026 * kd)
        fd2 = amin1 (1., fd2)
        fp2 = 1. - fd2
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Sediment bulk density `bd` (`t/m^3`) | `res_sed(jsed)%bd` | [bd](../../../../introduction-1/reservoirs/sediment.res/bd.md) in `sediment.res` (overwritten for `fd2`) |
| Sediment organic carbon `%` | `res_sed(jsed)%carbon` | [carbon](../../../../introduction-1/reservoirs/sediment.res/carbon.md) (`kd` uses `koc * carbon / 100.`) |
| Active benthic $F_{d,\text{sed}}$ | `amin1(1., 1. / (.8 + .026 * kd))` | Hardcoded overwrite on `#L68-L70` in `res_pest` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
