# Solid-Liquid Partitioning

Pesticides in the water column partition instantaneously between dissolved and particulate (sediment-sorbed) phases as a function of the pesticide solid-liquid partition coefficient and the suspended sediment concentration in the liquid water phase:

$$F_d = \frac{1}{1 + K_d \cdot conc_{\text{sed}}} \qquad \text{8:4.1.1}$$

where:

- $F_d$ is the fraction of total water-column pesticide in the dissolved phase (dimensionless),
- $K_d$ is the pesticide solid-liquid partition coefficient ($\text{L/kg}$, numerically equivalent to $\text{m}^3\text{/metric ton}$), and
- $conc_{\text{sed}}$ is the mass of suspended sediment per unit volume of liquid water ($\text{kg/L}$, numerically equivalent to $\text{metric tons/m}^3$).

The particulate fraction is the complement of the dissolved fraction:

$$F_p = \frac{K_d \cdot conc_{\text{sed}}}{1 + K_d \cdot conc_{\text{sed}}} = 1 - F_d \qquad \text{8:4.1.2}$$

where:

- $F_p$ is the fraction of total water-column pesticide in the particulate (sorbed) phase (dimensionless),
- $K_d$ is the pesticide solid-liquid partition coefficient ($\text{L/kg}$),
- $conc_{\text{sed}}$ is the suspended sediment mass per unit liquid water volume ($\text{kg/L}$), and
- $F_d$ is the dissolved pesticide fraction (dimensionless).

Equations 8:4.1.1 and 8:4.1.2 hold for any consistent reciprocal unit pair whose product $K_d \cdot conc_{\text{sed}}$ is dimensionless (for example, $\text{L/kg}$ with $\text{kg/L}$ as implemented in SWAT+, or $\text{m}^3\text{/g}$ with $\text{g/m}^3$ as written in SWAT 2009).

SWAT+ computes the partition coefficient from the pesticide organic-carbon adsorption coefficient and the organic carbon percentage of suspended sediment:

$$K_d = K_{\text{oc}} \cdot \frac{\text{OC}_{\text{sed}}}{100} \qquad \text{8:4.1.3}$$

where:

- $K_d$ is the pesticide solid-liquid partition coefficient ($\text{L/kg}$),
- $K_{\text{oc}}$ is the pesticide soil adsorption coefficient normalized for organic carbon content ($\text{L/kg}$ or $\text{mL/g}$), and
- $\text{OC}_{\text{sed}}$ is the organic carbon content of suspended and benthic sediment ($\%$).

SWAT+ evaluates the suspended sediment mass per unit liquid water volume by subtracting the solid volume occupied by suspended sediment from the total stored reservoir volume:

$$conc_{\text{sed}} = \frac{m_{\text{sed}}}{V - m_{\text{sed}} / \rho_s} \qquad \text{8:4.1.4}$$

where:

- $conc_{\text{sed}}$ is the suspended sediment mass per unit liquid water volume ($\text{metric tons/m}^3$, numerically equal to $\text{kg/L}$),
- $m_{\text{sed}}$ is the mass of suspended sediment stored in the reservoir ($\text{metric tons}$),
- $V$ is the total stored reservoir volume ($\text{m}^3$), and
- $\rho_s$ is the sediment particle density ($2.65\;\text{metric tons/m}^3$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:4.1.1 Dissolved pesticide fraction | $F_d = 1 / (1 + K_d \cdot conc_{\text{sed}})$ | **Upper-clamped in `res_pest`** (`fd1 = amin1 (1., fd1)`) using dynamic `kd` and sediment-volume-adjusted `sedmass_watervol` |
| 8:4.1.2 Particulate pesticide fraction | $F_p = (K_d \cdot conc_{\text{sed}}) / (1 + K_d \cdot conc_{\text{sed}}) = 1 - F_d$ | **Exact complement in `res_pest`** (`fp1 = 1. - fd1`) |
| 8:4.1.3 Partition coefficient from organic carbon | $K_d = K_{\text{oc}} \cdot \text{OC}_{\text{sed}} / 100$ | **Active in `res_pest`** from `pestdb%koc` (`soil_ads`) and `res_sed%carbon` (`carbon`); replaces SWAT 2009 $K_{\text{ow}}$/solubility correlations |
| 8:4.1.4 Sediment-volume-adjusted concentration | $conc_{\text{sed}} = m_{\text{sed}} / (V - m_{\text{sed}} / \rho_s)$ | **Active in `res_pest`** (`sedmass_watervol` with $\rho_s = 2.65\;\text{metric tons/m}^3$); denominator has no zero/negative guard |

When stored reservoir volume exceeds 1 cubic meter ([res_pest.f90#L40](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)), [res_pest.f90#L53-L60](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L53-L60) computes the suspended-sediment-to-liquid-water ratio `sedmass_watervol`, partition coefficient `kd`, upper-clamped dissolved fraction `fd1`, and sorbed fraction `fp1`:

[res_pest.f90#L53-L60](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L53-L60)

```fortran
        !! sor conc/sol conc = Koc * frac_oc = Kd -> (sor mass/mass sed) / (sol mass/mass water) = Kd
        !! -> sor mass/sol mass = Kd * (kg sed)/(L water) --> sol mass/tot mass = 1 / (1 + Kd * (kg sed)/(L water))
        !! water column --> kg sed/L water = t/m3 = t / (m3 - (t * m3/t)) --> sedvol = sed/particle density(2.65)
        sedmass_watervol = (res(jres)%sed) / (res(jres)%flo - (res(jres)%sed / 2.65))
        kd = pestdb(ipest_db)%koc * res_sed(jsed)%carbon / 100.
        fd1 = 1. / (1. + kd * sedmass_watervol)
        fd1 = amin1 (1., fd1)
        fp1 = 1. - fd1
```

Three code details apply:

- Line 59 clamps `fd1` from above at `1.` via `amin1 (1., fd1)`. Line 56 has no zero or negative guard on the denominator `res(jres)%flo - (res(jres)%sed / 2.65)` if solid sediment volume were ever to reach or exceed total stored volume (`amin1` does not guard negative results).
- Input column `soil_ads` in `pesticide.pes` is read into `pestdb(ipest_db)%koc` ([pest_parm_read.f90#L48](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L48); declared at [pesticide_data_module.f90#L7](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_data_module.f90#L7)) and is calibratable through `pst_koc` ([cal_parm_select.f90#L634-L636](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L634-L636)). Input column `carbon` in `sediment.res` is read into `res_sed(jsed)%carbon` ([res_read_sed.f90#L55](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_sed.f90#L55); declared at [reservoir_data_module.f90#L102](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L102)) and is not calibrated in [cal_parm_select.f90#L728](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L728) (which modifies only channel sediment carbon `sd_ch%carbon`).
- Although an inline declaration comment at [res_pest.f90#L21](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L21) mislabels `fp1` as a benthic soluble fraction, lines 58–60 compute `fd1` and `fp1` as the water-column dissolved and particulate fractions.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $F_d$ | `fd1` | Water-column dissolved fraction computed in `res_pest` (capped at `1.`) |
| $F_p$ | `fp1` | Water-column particulate fraction (`1. - fd1`) computed in `res_pest` |
| $K_d$ | `kd` | Solid-liquid partition coefficient (`L/kg`, equivalent to `m^3/metric ton`) computed in `res_pest` |
| $K_{\text{oc}}$ | `pestdb(ipest_db)%koc` | Input column [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` (calibratable via `pst_koc`) |
| $\text{OC}_{\text{sed}}$ | `res_sed(jsed)%carbon` | Input column [carbon](../../../../introduction-1/reservoirs/sediment.res/carbon.md) in `sediment.res` |
| $conc_{\text{sed}}$ | `sedmass_watervol` | Suspended sediment mass per liquid water volume (`metric tons/m^3` = `kg/L`) computed in `res_pest` |
| $m_{\text{sed}}$ | `res(jres)%sed` | Stored reservoir suspended sediment (`metric tons`; see [Sediment mass balance and initial storage](../../sediment-in-water-bodies/mass-balance.md)) |
| $V$ | `res(jres)%flo` | Total reservoir water volume (`m^3`; see [Impoundment Water Routing](../../impoundment-water-routing/README.md)) |
| $\rho_s$ | `2.65` | Built-in constant sediment particle density (`metric tons/m^3`) |

### Changes from SWAT 2009

SWAT 2009 (§8:4.1.1, Eqs. 8:4.1.1–8:4.1.5) expressed $K_d$ in cubic meters per gram and $conc_{\text{sed}}$ in grams per cubic meter, and presented Chapra (1997) empirical correlations estimating $K_d$ from the octanol-water partition coefficient and water solubility (Eqs. 8:4.1.3–8:4.1.5). SWAT+ omits those octanol-water and solubility correlations, computes $K_d$ directly from the pesticide organic-carbon adsorption coefficient (`soil_ads`) and reservoir sediment organic carbon (`carbon`), subtracts solid sediment volume using a particle density of 2.65 metric tons per cubic meter when computing $conc_{\text{sed}}$, and caps the dissolved fraction at 1.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.1.1, Eqs. 8:4.1.1–8:4.1.5. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=580)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
