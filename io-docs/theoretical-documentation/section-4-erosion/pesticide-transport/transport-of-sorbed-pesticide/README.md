# Transport of Sorbed Pesticide

Pesticide attached to soil particles in the surface soil layer may be detached and transported with eroded sediment in surface runoff to the main channel. Because this phase is associated with sediment loading from the HRU, changes in sediment yield directly affect sorbed pesticide loss. The amount of pesticide transported with sediment is calculated with a loading function developed by McElroy et al. (1976) and modified by Williams and Hann (1978):

$$pst_{\text{sed}} = 0.001\,C_{\text{solidphase}}\,\frac{sed}{\text{area}_{\text{hru}}}\,\varepsilon_{\text{pst:sed}} \qquad \text{4:3.3.1}$$

where:

* $pst_{\text{sed}}$ is sorbed pesticide transported to the main channel in surface runoff (kg pst/ha),
* $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to sediment in soil layer 1 (g pst/metric ton soil),
* $sed$ is daily sediment yield (metric tons),
* $\text{area}_{\text{hru}}$ is HRU area (ha), and
* $\varepsilon_{\text{pst:sed}}$ is the pesticide enrichment ratio (dimensionless; see [Enrichment Ratio](enrichment-ratio.md)).

To express $C_{\text{solidphase}}$ in terms of total layer-1 pesticide mass, the dissolved and sorbed phases are summed:

$$pst_{s,1} = 0.01\left(C_{\text{solution}}\,SAT_{1} + C_{\text{solidphase}}\,\rho_{b,1}\,depth_{1}\right) \qquad \text{4:3.3.2}$$

where:

* $pst_{s,1}$ is the total pesticide in layer 1 (kg pst/ha),
* $C_{\text{solution}}$ is the dissolved pesticide concentration (mg/L or g/ton),
* $SAT_{1}$ is the drainable porosity of layer 1 (mm H2O),
* $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to sediment in soil layer 1 (g pst/metric ton soil),
* $\rho_{b,1}$ is bulk density of layer 1 ($\text{Mg/m}^{3}$), and
* $depth_{1}$ is the thickness of layer 1 (mm).

Substituting Equation 4:3.1.1 ($C_{\text{solution}} = C_{\text{solidphase}} / K_p$) yields:

$$pst_{s,1} = 0.01\left(\frac{C_{\text{solidphase}}}{K_p}\,SAT_{1} + C_{\text{solidphase}}\,\rho_{b,1}\,depth_{1}\right) \qquad \text{4:3.3.3}$$

where:

* $pst_{s,1}$ is the total pesticide in layer 1 (kg pst/ha),
* $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to sediment in soil layer 1 (g pst/metric ton soil),
* $K_p$ is the soil adsorption coefficient ($\text{m}^{3}\text{/Mg}$),
* $SAT_{1}$ is the drainable porosity of layer 1 (mm H2O),
* $\rho_{b,1}$ is bulk density of layer 1 ($\text{Mg/m}^{3}$), and
* $depth_{1}$ is the thickness of layer 1 (mm).

Rearranging Equation 4:3.3.3 gives the sorbed pesticide concentration:

$$C_{\text{solidphase}} = \frac{100\,K_p\,pst_{s,1}}{SAT_{1} + K_p\,\rho_{b,1}\,depth_{1}} \qquad \text{4:3.3.4}$$

where:

* $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to sediment in soil layer 1 (g pst/metric ton soil),
* $K_p$ is the soil adsorption coefficient ((mg/kg)/(mg/L) or $\text{m}^{3}\text{/ton}$),
* $pst_{s,1}$ is the total pesticide in layer 1 (kg pst/ha),
* $SAT_{1}$ is the drainable porosity of layer 1 (mm H2O),
* $\rho_{b,1}$ is bulk density of layer 1 ($\text{Mg/m}^{3}$), and
* $depth_{1}$ is the thickness of layer 1 (mm).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sorbed pesticide sediment loading | 4:3.3.1 | Modified ([`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L40-L49)). Bounds load to `[0., pest_init]` and uses `erorgn` override when `> 0.001` instead of a dedicated pesticide enrichment parameter. |
| Surface sorbed pesticide concentration | 4:3.3.2–4:3.3.4 | Divergent ([`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L31-L38)). Uses `phys(1)%ul` and adds `+ 1.e-10` to `zdb1`, but computes `kd = koc * tot(1)%c / 100.` using carbon mass (kg C/ha) instead of `%` carbon (`cbn(1)`). |

During runoff events with positive precipitation and sediment yield ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L524-L527)), [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L31-L38) computes `kd`, `zdb1`, and sorbed concentration `conc` (Equation 4:3.3.4) whenever layer-1 pesticide mass is at least `0.0001` kg/ha:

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

After setting enrichment ratio `er` (see [Enrichment Ratio](enrichment-ratio.md)), [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L46-L49) evaluates Equation 4:3.3.1, bounds the load to `[0., pest_init]`, and subtracts it from layer 1:

[`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L46-L49)

```fortran
            hpestb_d(j)%pest(k)%sed = .001* sedyld(j) * conc * er / hru(j)%area_ha
            if (hpestb_d(j)%pest(k)%sed < 0.) hpestb_d(j)%pest(k)%sed = 0.
            if (hpestb_d(j)%pest(k)%sed > pest_init) hpestb_d(j)%pest(k)%sed = pest_init
            cs_soil(j)%ly(1)%pest(k) = pest_init - hpestb_d(j)%pest(k)%sed
```

Two implementation discrepancies apply in [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L35-L44): line 35 computes `kd = pestdb(ipest_db)%koc * soil1(j)%tot(1)%c / 100.` using total layer-1 organic carbon mass (kg C/ha) rather than percent organic carbon `soil1(j)%cbn(1)` (as in `pest_lch`), a mismatch confirmed by run at this commit in the model-issues log (using `pestdb(ipest_db)%koc` from [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` and [carbon](../../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol`); and lines 40–44 read `hru(j)%hyd%erorgn` instead of a dedicated pesticide enrichment override.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{sed}}$ | `hpestb_d(j)%pest(k)%sed` | Calculated in [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L46-L48) (kg pst/ha) |
| $C_{\text{solidphase}}$, $C_{\text{solution}}$ | `conc` (dissolved phase eliminated via `kd`) | Sorbed pesticide concentration in [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L38) (g pst/metric ton) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $\text{area}_{\text{hru}}$ | `hru(j)%area_ha` | Copied from `ob(iob)%area_ha` ([area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con`) |
| $\varepsilon_{\text{pst:sed}}$ | `er` (`hru(j)%hyd%erorgn` or `enratio`) | [Enrichment Ratio](enrichment-ratio.md) |
| $pst_{s,1}$ | `pest_init` (`cs_soil(j)%ly(1)%pest(k)`) | Layer-1 pesticide mass (kg pst/ha) |
| $SAT_1$ | `soil(j)%phys(1)%ul` | Layer-1 drainable porosity above wilting point (mm H2O) |
| $\rho_{b,1}$, $depth_1$ | `soil(j)%phys(1)%bd`, `soil(j)%phys(1)%thick` | [bd](../../../../introduction-1/soils/soils.sol/bd.md), [dp](../../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` ($\text{Mg/m}^{3}$, mm) |
| $K_p$ | `kd` (`koc * tot(1)%c / 100.`) | Partition coefficient computed in [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L35) ($\text{m}^{3}\text{/Mg}$) |

### Changes from SWAT 2009

* Retains Equations 4:3.3.1–4:3.3.4 using the first HRU soil layer (split to 10 mm during initialization when the input first layer exceeds 19.5 mm) and layer drainable porosity above wilting point instead of total saturation porosity.
* Adds a `1.e-10` denominator guard and skips soil layers containing less than `0.0001` kg pst/ha (active carbon-unit and enrichment-override discrepancies are documented under **Source Code Implementation**).

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading functions for assessment of water pollution from nonpoint sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:3.3, Eqs. 4:3.3.1–4:3.3.4, pp. 285–286. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=310)
* Williams, J. R. (1995). Chapter 25: The EPIC model. In V. P. Singh (Ed.), *Computer models of watershed hydrology* (pp. 909–1000). Water Resources Publications.
* Williams, J. R., and R. W. Hann. (1978). *Optimal operation of large agricultural watersheds with water quality constraints*. Texas Water Resources Institute, Technical Report No. 96.
