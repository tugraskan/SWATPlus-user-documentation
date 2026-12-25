# Transport of Sorbed Pesticide

Pesticide attached to soil particles in the surface soil layer may be detached and transported with eroded sediment in surface runoff. SWAT+ calculates sediment-bound pesticide yield using the loading function developed by McElroy et al. (1976) and modified by Williams and Hann (1978):

$$pst_{\text{sed}} = 0.001\,C_{\text{solidphase}}\,\frac{sed}{area_{hru}}\,\varepsilon_{\text{pst:sed}} \qquad \text{4:3.3.1}$$

where:

* $pst_{\text{sed}}$ is sorbed pesticide transported to the main channel in surface runoff ($\text{kg pst/ha}$),
* $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to sediment in soil layer 1 ($\text{g pst/metric ton soil}$),
* $sed$ is daily sediment yield (metric tons),
* $area_{hru}$ is HRU area (ha), and
* $\varepsilon_{\text{pst:sed}}$ is the pesticide enrichment ratio (dimensionless; see [Enrichment Ratio](enrichment-ratio.md)).

To express $C_{\text{solidphase}}$ in terms of total layer-1 pesticide mass, the dissolved and sorbed phases are summed:

$$pst_{s,1} = 0.01 \cdot \left(C_{\text{solution}} \cdot SAT_{1} + C_{\text{solidphase}} \cdot \rho_{b,1} \cdot depth_{1}\right) \qquad \text{4:3.3.2}$$

where:

* $pst_{s,1}$ is the total pesticide in layer 1 ($\text{kg pst/ha}$),
* $C_{\text{solution}}$ is the dissolved pesticide concentration ($\text{mg/L}$ or $\text{g/ton}$),
* $SAT_{1}$ is the drainable porosity of layer 1 ($\text{mm H}_{2}\text{O}$),
* $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to sediment in soil layer 1 ($\text{g pst/metric ton soil}$),
* $\rho_{b,1}$ is bulk density of layer 1 ($\text{Mg/m}^{3}$), and
* $depth_{1}$ is the thickness of layer 1 ($\text{mm}$).

Substituting Equation 4:3.1.1 ($C_{\text{solution}} = C_{\text{solidphase}} / K_p$) yields:

$$pst_{s,1} = 0.01 \cdot \left(\frac{C_{\text{solidphase}}}{K_p} \cdot SAT_{1} + C_{\text{solidphase}} \cdot \rho_{b,1} \cdot depth_{1}\right) \qquad \text{4:3.3.3}$$

where:

* $pst_{s,1}$ is the total pesticide in layer 1 ($\text{kg pst/ha}$),
* $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to sediment in soil layer 1 ($\text{g pst/metric ton soil}$),
* $K_p$ is the soil adsorption coefficient ($\text{m}^{3}\text{/Mg}$),
* $SAT_{1}$ is the drainable porosity of layer 1 ($\text{mm H}_{2}\text{O}$),
* $\rho_{b,1}$ is bulk density of layer 1 ($\text{Mg/m}^{3}$), and
* $depth_{1}$ is the thickness of layer 1 ($\text{mm}$).

Rearranging Equation 4:3.3.3 gives the sorbed pesticide concentration:

$$C_{\text{solidphase}} = \frac{100 \cdot K_p \cdot pst_{s,1}}{SAT_{1} + K_p \cdot \rho_{b,1} \cdot depth_{1}} \qquad \text{4:3.3.4}$$

where:

* $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to sediment in soil layer 1 ($\text{g pst/metric ton soil}$),
* $K_p$ is the soil adsorption coefficient ($\text{(mg/kg)/(mg/L)}$ or $\text{m}^{3}\text{/ton}$),
* $pst_{s,1}$ is the total pesticide in layer 1 ($\text{kg pst/ha}$),
* $SAT_{1}$ is the drainable porosity of layer 1 ($\text{mm H}_{2}\text{O}$),
* $\rho_{b,1}$ is bulk density of layer 1 ($\text{Mg/m}^{3}$), and
* $depth_{1}$ is the thickness of layer 1 ($\text{mm}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sorbed pesticide sediment loading | 4:3.3.1 | Modified (`pest_pesty`). Bounds load to `[0., pest_init]` and uses `erorgn` override when `> 0.001` instead of a dedicated pesticide enrichment parameter. |
| Surface sorbed pesticide concentration | 4:3.3.2–4:3.3.4 | Divergent (`pest_pesty`). Uses `phys(1)%ul` and adds `+ 1.e-10` to `zdb1`, but computes `kd = koc * tot(1)%c / 100.` using carbon mass ($\text{kg C/ha}$) instead of `%` carbon (`cbn(1)`). |

During runoff events with positive precipitation and sediment yield (`hru_control#L525-L527`), [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L31-L38) computes the soil adsorption coefficient `kd`, storage denominator `zdb1`, and sorbed concentration `conc` (Equation 4:3.3.4) whenever layer-1 pesticide mass is at least `0.0001` kg/ha:

[`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L31-L38)

```fortran
          pest_init = cs_soil(j)%ly(1)%pest(k)

          if (pest_init >= .0001) then
            !! set kd
            kd = pestdb(ipest_db)%koc * soil1(j)%tot(1)%c / 100.
            zdb1 = soil(j)%phys(1)%ul + kd * soil(j)%phys(1)%bd * soil(j)%phys(1)%thick
            !! units: mm + (m^3/ton)*(ton/m^3)*mm = mm
            conc = 100. * kd * pest_init / (zdb1 + 1.e-10)
```

After setting enrichment ratio `er` (owned in [Enrichment Ratio](enrichment-ratio.md)), [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L46-L49) evaluates Equation 4:3.3.1, bounds the load to `[0., pest_init]`, and subtracts it from layer 1:

[`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L46-L49)

```fortran
            hpestb_d(j)%pest(k)%sed = .001* sedyld(j) * conc * er / hru(j)%area_ha
            if (hpestb_d(j)%pest(k)%sed < 0.) hpestb_d(j)%pest(k)%sed = 0.
            if (hpestb_d(j)%pest(k)%sed > pest_init) hpestb_d(j)%pest(k)%sed = pest_init
            cs_soil(j)%ly(1)%pest(k) = pest_init - hpestb_d(j)%pest(k)%sed
```

By source reading, [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L35) evaluates `kd = pestdb(ipest_db)%koc * soil1(j)%tot(1)%c / 100.` using total layer-1 carbon pool mass `soil1(j)%tot(1)%c` ($\text{kg C/ha}$) rather than percent organic carbon `soil1(j)%cbn(1)` ($\text{\%}$ as in `pest_lch`), inflating `kd` by roughly $M_{\text{soil},1}/100$ relative to Equation 4:3.1.2 (using `pestdb(ipest_db)%koc` from [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` and [carbon](../../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{sed}}$ | `hpestb_d(j)%pest(k)%sed` | Calculated in `pest_pesty` ($\text{kg pst/ha}$) |
| $C_{\text{solidphase}}$, $C_{\text{solution}}$ | `conc` (dissolved phase eliminated via `kd`) | Sorbed pesticide concentration in `pest_pesty` ($\text{g pst/metric ton}$) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $area_{hru}$ | `hru(j)%area_ha` | HRU area (ha) |
| $\varepsilon_{\text{pst:sed}}$ | `er` (`hru(j)%hyd%erorgn` or `enratio`) | [Enrichment Ratio](enrichment-ratio.md) |
| $pst_{s,1}$ | `pest_init` (`cs_soil(j)%ly(1)%pest(k)`) | Layer-1 pesticide mass ($\text{kg pst/ha}$) |
| $SAT_1$ | `soil(j)%phys(1)%ul` | Layer-1 drainable porosity (`(por - wp) * thick`, $\text{mm H}_{2}\text{O}$) |
| $\rho_{b,1}$, $depth_1$ | `soil(j)%phys(1)%bd`, `soil(j)%phys(1)%thick` | [bd](../../../../introduction-1/soils/soils.sol/bd.md), [dp](../../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` ($\text{Mg/m}^{3}$, $\text{mm}$) |
| $K_p$ | `kd` (`koc * tot(1)%c / 100.`) | Partition coefficient computed in `pest_pesty` ($\text{m}^{3}\text{/Mg}$) |

### Changes from SWAT 2009

* Uses `soil(j)%phys(1)%thick` (split to 10 mm by `soils_init` when the input first layer exceeds 19.5 mm) and drainable porosity (`phys(1)%ul`) rather than total saturation porosity.
* Replaces SWAT 2009's `%` organic carbon variable with `soil1(j)%tot(1)%c` ($\text{kg C/ha}$) in `pest_pesty`, adds `+ 1.e-10` to `zdb1`, skips pools below `0.0001` kg/ha, and reads `hru(j)%hyd%erorgn` instead of a dedicated pesticide enrichment parameter.

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading functions for assessment of water pollution from nonpoint sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:3.3, Eqs. 4:3.3.1–4:3.3.4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Williams, J. R. (1995). Chapter 25: The EPIC model. In V. P. Singh (Ed.), *Computer models of watershed hydrology* (pp. 909–1000). Water Resources Publications.
* Williams, J. R., and R. W. Hann. (1978). *Optimal operation of large agricultural watersheds with water quality constraints*. Texas Water Resources Institute, Technical Report No. 96.
