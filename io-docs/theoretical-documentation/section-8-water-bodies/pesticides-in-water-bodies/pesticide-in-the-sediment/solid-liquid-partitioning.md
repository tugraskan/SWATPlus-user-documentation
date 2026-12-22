# Solid-Liquid Partitioning

As in the water layer, pesticides in the sediment layer partition into particulate and dissolved forms. Calculation of solid-liquid partitioning in the sediment layer requires a solid concentration. The concentration of solid particles in the sediment layer is defined as:

$$conc_{\text{sed}}^* = \frac{M_{\text{sed}}}{V_{\text{tot}}} \qquad \text{8:4.2.1}$$

where:

- $conc_{\text{sed}}^*$ is the concentration of solid particles in the sediment layer ($\text{g/m}^3$),
- $M_{\text{sed}}$ is the mass of solid particles in the sediment layer ($\text{g}$), and
- $V_{\text{tot}}$ is the total volume of the sediment layer ($\text{m}^3$).

Mass and volume are also used to define the porosity and particle density of the sediment layer. In the sediment layer, porosity is the fraction of the total volume in the liquid phase:

$$\phi = \frac{V_{\text{wtr}}}{V_{\text{tot}}} \qquad \text{8:4.2.2}$$

where:

- $\phi$ is the porosity (dimensionless),
- $V_{\text{wtr}}$ is the volume of water in the sediment layer ($\text{m}^3$), and
- $V_{\text{tot}}$ is the total volume of the sediment layer ($\text{m}^3$).

The fraction of the volume in the solid phase is then defined as:

$$1 - \phi = \frac{V_{\text{sed}}}{V_{\text{tot}}} \qquad \text{8:4.2.3}$$

where:

- $\phi$ is the porosity (dimensionless),
- $V_{\text{sed}}$ is the volume of solids in the sediment layer ($\text{m}^3$), and
- $V_{\text{tot}}$ is the total volume of the sediment layer ($\text{m}^3$).

The density of sediment particles is defined as:

$$\rho_s = \frac{M_{\text{sed}}}{V_{\text{sed}}} \qquad \text{8:4.2.4}$$

where:

- $\rho_s$ is the particle density ($\text{g/m}^3$),
- $M_{\text{sed}}$ is the mass of solid particles in the sediment layer ($\text{g}$), and
- $V_{\text{sed}}$ is the volume of solids in the sediment layer ($\text{m}^3$).

Solving Equation 8:4.2.3 for $V_{\text{tot}}$ and Equation 8:4.2.4 for $M_{\text{sed}}$ and substituting into Equation 8:4.2.1 yields:

$$conc_{\text{sed}}^* = (1 - \phi) \cdot \rho_s \qquad \text{8:4.2.5}$$

where:

- $conc_{\text{sed}}^*$ is the concentration of solid particles in the sediment layer ($\text{g/m}^3$),
- $\phi$ is the porosity (dimensionless), and
- $\rho_s$ is the particle density ($\text{g/m}^3$).

Typical values of porosity and particle density for fine-grained sediments are $\phi = 0.8\text{--}0.95$ and $\rho_s = 2.4\text{--}2.7 \times 10^6\,\text{g/m}^3$ (Chapra, 1997). Assuming $\phi = 0.8$ and $\rho_s = 2.6 \times 10^6\,\text{g/m}^3$, the concentration of solid particles in the sediment layer is $5.2 \times 10^5\,\text{g/m}^3$.

The fraction of pesticide in each phase is then calculated as:

$$F_{d,\text{sed}} = \frac{1}{\phi + (1 - \phi) \cdot \rho_s \cdot K_d} \qquad \text{8:4.2.6}$$

where:

- $F_{d,\text{sed}}$ is the dissolved pesticide factor in the sediment layer (dimensionless),
- $\phi$ is the porosity (dimensionless),
- $\rho_s$ is the particle density ($\text{g/m}^3$), and
- $K_d$ is the pesticide partition coefficient ($\text{m}^3\text{/g}$).

$$F_{p,\text{sed}} = 1 - F_{d,\text{sed}} \qquad \text{8:4.2.7}$$

where:

- $F_{p,\text{sed}}$ is the particulate pesticide fraction in the sediment layer (dimensionless), and
- $F_{d,\text{sed}}$ is the dissolved pesticide fraction in the sediment layer (dimensionless).

The pesticide partition coefficient $K_d$ used for the sediment layer is the same coefficient computed for [water-column solid-liquid partitioning](../pesticide-in-the-water/solid-liquid-partitioning.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:4.2.1–8:4.2.5 Sediment solid concentration, porosity, and density | $conc_{\text{sed}}^* = (1 - \phi)\,\rho_s$ | **Not computed explicitly in `res_pest`**; `#L63` evaluates `bd / (1. - bd / 2.65)` from `sediment.res`, then `#L68` overwrites `fd2` using fixed constants `0.8` and `0.026` |
| 8:4.2.6 Benthic dissolved factor | $F_{d,\text{sed}} = 1 / [\phi + (1 - \phi)\,\rho_s\,K_d]$ | **Overwritten with hardcoded constants in `res_pest`** (`amin1(1., 1. / (.8 + .026 * kd))` at `#L68-L69`, ignoring `bd`, clamping at `1.`, and reducing the sorption term 20-fold relative to `0.52 * kd`) |
| 8:4.2.7 Benthic particulate fraction | $F_{p,\text{sed}} = 1 - F_{d,\text{sed}}$ | **Computed but unused in `res_pest`** (`fp2 = 1. - fd2` at `#L66` and `#L70` is never read) |

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), the shared partition coefficient `kd = pestdb(ipest_db)%koc * res_sed(jsed)%carbon / 100.` (units `(mg/kg)/(mg/L)`, equivalent to `L/kg` or cubic meters per metric ton) is computed at [`res_pest.f90#L57`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L57). Lines `63–66` then compute a dynamic benthic dissolved mass fraction from `sediment.res` bulk density [bd](../../../../introduction-1/reservoirs/sediment.res/bd.md) (`res_sed(jsed)%bd`, metric tons per cubic meter) and particle density `2.65` metric tons per cubic meter, but lines `68–70` immediately overwrite `fd2` and `fp2`:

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

By source reading, three code-level discrepancies affect the active benthic partitioning calculation:

- **Hardcoded overwrite and 20-fold sorption-coefficient discrepancy:** Lines `63–66` are immediately overwritten by lines `68–70`, so `res_sed(jsed)%bd` has no effect on `fd2`. For the commented defaults $\phi = 0.8$ and $\rho_s = 2.6$ metric tons per cubic meter ($2.6 \times 10^6\,\text{g/m}^3$), $(1 - \phi)\rho_s = 0.52$ metric tons per cubic meter, so Equation 8:4.2.6 with `kd` in `L/kg` (cubic meters per metric ton) requires `0.52 * kd` in the denominator. The code uses `.026 * kd` (`0.01 * 2.6`), which drops the solid-fraction factor `1 - 0.8 = 0.2` and multiplies by `0.01` even though `kd` already incorporates `res_sed(jsed)%carbon / 100.`, making the sorption term 20 times smaller than `0.52 * kd`.
- **Upper cap at `1.`:** Equation 8:4.2.6 evaluates to $1/\phi = 1.25$ as $K_d \to 0$ (representing the pore-water-to-bulk-concentration ratio rather than a bounded mass fraction), whereas [`res_pest.f90#L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L69) clamps `fd2` to at most `1.` whenever `kd < 0.2 / 0.026` (approximately `7.69 L/kg`).
- **Unused `fp2` and mislabeled declaration comment:** `fp2` is assigned at lines `66` and `70` and never read in `res_pest`; only `fd2` is used downstream in [diffusive exchange](diffusion.md) ([`res_pest.f90#L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L125)). The declaration comment on `fd2` at [`res_pest.f90#L20`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L20) also mislabels it as water-column sorbed fraction.

In calibration ([`cal_parm_select.f90#L634-L635`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L634-L635)), `pestdb%koc` can be adjusted via `pst_koc`; reservoir `res_sed%carbon` and `res_sed%bd` are not exposed in `cal_parm_select`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $conc_{\text{sed}}^*$ | Not computed explicitly | Collapsed into fixed constant `.026` at [`res_pest.f90#L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L68) (after overwritten `sedmass_watervol` at `#L63`) |
| $M_{\text{sed}}$, $V_{\text{tot}}$, $V_{\text{wtr}}$, $V_{\text{sed}}$ | Not tracked explicitly | Conceptual derivation terms eliminated in [`res_pest.f90#L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L68) |
| $\phi$ | Fixed `0.8` in active `#L68` | Hardcoded constant in [`res_pest.f90#L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L68) (overwrites `1. - res_sed(jsed)%bd / 2.65` at `#L63`) |
| $\rho_s$ | Fixed `2.65` (overwritten) / `0.026` factor (active) | Built-in constant at [`res_pest.f90#L63`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L63); fixed `0.01 * 2.6` factor at `#L68` |
| $K_d$ | `kd = pestdb(ipest_db)%koc * res_sed(jsed)%carbon / 100.` (`L/kg`) | Input column [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) (`pestdb%koc`, `pesticide.pes`) and [carbon](../../../../introduction-1/reservoirs/sediment.res/carbon.md) (`sediment.res`); see [water-column solid-liquid partitioning](../pesticide-in-the-water/solid-liquid-partitioning.md) |
| $F_{d,\text{sed}}$ | `fd2 = amin1 (1., 1. / (.8 + .026 * kd))` | Active benthic factor in [`res_pest.f90#L68-L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L68-L69) |
| $F_{p,\text{sed}}$ | `fp2 = 1. - fd2` | Computed at [`res_pest.f90#L70`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L70) but never read |

### Changes from SWAT 2009

SWAT 2009 defined benthic solid-liquid partitioning using Equations 8:4.2.1–8:4.2.7 with reference fine-sediment defaults $\phi = 0.8$ and $\rho_s = 2.6 \times 10^6\,\text{g/m}^3$ (giving $(1 - \phi)\rho_s = 5.2 \times 10^5\,\text{g/m}^3$). SWAT+ computes $K_d$ from `pesticide.pes` `soil_ads` (`pestdb%koc`) and `sediment.res` `carbon` rather than octanol-water correlations, evaluates a dynamic bulk-density partitioning expression from `sediment.res` `bd`, and then immediately overwrites `fd2` with `amin1(1., 1. / (.8 + .026 * kd))`, ignoring `bd` and reducing the effective sorption term 20-fold relative to `0.52 * kd`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2.1, Eqs. 8:4.2.1–8:4.2.7. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=584)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
