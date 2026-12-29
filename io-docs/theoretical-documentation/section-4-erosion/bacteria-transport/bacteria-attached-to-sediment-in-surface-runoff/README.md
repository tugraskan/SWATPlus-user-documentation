# Bacteria Attached to Sediment in Surface Runoff

Bacteria sorbed to surface soil particles may be detached and transported with eroded sediment in surface runoff to the main channel. Because this form of bacteria is associated with sediment loading from the HRU, changes in sediment yield are reflected directly in sediment-bound bacteria loading. The amount of bacteria transported with sediment is calculated with the loading function developed by McElroy et al. (1976) and modified by Williams and Hann (1978) for nutrients:

$$bact_{\text{lp,sed}} = 0.0001\,conc_{\text{sedlpbact}}\,\frac{sed}{\text{area}_{\text{hru}}}\,\varepsilon_{\text{bact:sed}} \qquad \text{4:4.2.1}$$

where:

* $bact_{\text{lp,sed}}$ is less-persistent bacteria transported with sediment ($\text{\# cfu/m}^{2}$),
* $conc_{\text{sedlpbact}}$ is the concentration of less-persistent bacteria attached to sediment in the surface layer ($\text{\# cfu/metric ton soil}$),
* $sed$ is daily sediment yield (metric tons),
* $\text{area}_{\text{hru}}$ is HRU area (ha), and
* $\varepsilon_{\text{bact:sed}}$ is the bacteria enrichment ratio (dimensionless; see [Enrichment Ratio](enrichment-ratio.md)).

Persistent bacteria attached to eroded sediment follow the same loading form:

$$bact_{\text{p,sed}} = 0.0001\,conc_{\text{sedpbact}}\,\frac{sed}{\text{area}_{\text{hru}}}\,\varepsilon_{\text{bact:sed}} \qquad \text{4:4.2.2}$$

where:

* $bact_{\text{p,sed}}$ is persistent bacteria transported with sediment ($\text{\# cfu/m}^{2}$),
* $conc_{\text{sedpbact}}$ is the concentration of persistent bacteria attached to sediment in the surface layer ($\text{\# cfu/metric ton soil}$),
* $sed$ is daily sediment yield (metric tons),
* $\text{area}_{\text{hru}}$ is HRU area (ha), and
* $\varepsilon_{\text{bact:sed}}$ is the bacteria enrichment ratio (dimensionless; see [Enrichment Ratio](enrichment-ratio.md)).

The concentration of less-persistent bacteria sorbed to sediment in the surface soil layer is computed from the sorbed soil pool and bulk soil mass:

$$conc_{\text{sedlpbact}} = 1000\,\frac{bact_{\text{lp,sorb}}}{\rho_b\,depth_{\text{surf}}} \qquad \text{4:4.2.3}$$

where:

* $conc_{\text{sedlpbact}}$ is the concentration of less-persistent bacteria attached to sediment in the surface layer ($\text{\# cfu/metric ton soil}$),
* $bact_{\text{lp,sorb}}$ is less-persistent bacteria sorbed to surface soil ($\text{\# cfu/m}^{2}$),
* $\rho_b$ is first-layer bulk density ($\text{Mg/m}^{3}$), and
* $depth_{\text{surf}}$ is the surface soil layer thickness (mm; 10 mm in SWAT 2009).

Similarly, the concentration of persistent bacteria sorbed to sediment in the surface soil layer is:

$$conc_{\text{sedpbact}} = 1000\,\frac{bact_{\text{p,sorb}}}{\rho_b\,depth_{\text{surf}}} \qquad \text{4:4.2.4}$$

where:

* $conc_{\text{sedpbact}}$ is the concentration of persistent bacteria attached to sediment in the surface layer ($\text{\# cfu/metric ton soil}$),
* $bact_{\text{p,sorb}}$ is persistent bacteria sorbed to surface soil ($\text{\# cfu/m}^{2}$),
* $\rho_b$ is first-layer bulk density ($\text{Mg/m}^{3}$), and
* $depth_{\text{surf}}$ is the surface soil layer thickness (mm; 10 mm in SWAT 2009).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sediment-attached bacteria loading | 4:4.2.1–4:4.2.4 | Modified ([`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L33-L38)). Single pathogen array loop using `(1. - path_kd)` and `conv_wt` inside `if (enratio > 0.)` after `%surq` drains layer 1 to `0.`. |

Inside [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L33-L38), whenever `enratio > 0.` (see [Enrichment Ratio](enrichment-ratio.md)), SWAT+ computes the enriched sediment-attached pathogen concentration `cpath` using `path_kd = path_db(ipath_db)%kd` (from [kd](../../../../introduction-1/databases/pathogens.pth/kd.md) in `pathogens.pth`), multiplies by sediment yield per unit area, caps by the remaining layer-1 pool, and updates `cs_soil(j)%ly(1)%path(ipath)`:

[`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L33-L38)

```fortran
        if (enratio > 0.) then
          cpath = (1. - path_kd) * cs_soil(j)%ly(1)%path(ipath) * enratio / soil(j)%phys(1)%conv_wt
          hpath_bal(j)%path(ipath)%sed = .0001 * cpath * sedyld(j) / (hru(j)%area_ha + 1.e-6)
          hpath_bal(j)%path(ipath)%sed = Min(hpath_bal(j)%path(ipath)%sed, cs_soil(j)%ly(1)%path(ipath))
          cs_soil(j)%ly(1)%path(ipath) = cs_soil(j)%ly(1)%path(ipath) - hpath_bal(j)%path(ipath)%sed
        end if
```

From source reading:

* Line 34 multiplies by `(1. - path_kd)` and divides by `soil(j)%phys(1)%conv_wt`, which [`soil_nutcarb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L54) sets to `bd * thick / 100.` (`mg/kg => kg/ha`); consequently `1. / conv_wt = 100. / (bd * thick)`, which is $10\times$ smaller than the `1000 / (bd * depth)` scaling in Equations 4:4.2.3–4:4.2.4.
* Because lines 29–30 already subtract the entire remaining layer-1 pathogen pool into `surq`, `cs_soil(j)%ly(1)%path(ipath)` enters line 34 equal to `0.`, and `hpath_bal(j)%path(ipath)%sed` is never reset to `0.` on non-erosion days (`enratio <= 0.`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $bact_{\text{lp,sed}}$, $bact_{\text{p,sed}}$ | `hpath_bal(j)%path(ipath)%sed` | Calculated in [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L35-L36) ($\text{\# cfu/m}^{2}$; not reset when `enratio <= 0.`) |
| $conc_{\text{sedlpbact}}$, $conc_{\text{sedpbact}}$ | `cpath / enratio` (unweighted) | `cpath` includes `enratio` and divides by `soil(j)%phys(1)%conv_wt` (`bd * thick / 100.`) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $\text{area}_{\text{hru}}$ | `hru(j)%area_ha` | Copied from `ob(iob)%area_ha` ([area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con`; guarded with `+ 1.e-6`) |
| $\varepsilon_{\text{bact:sed}}$ | `enratio` | [Enrichment Ratio](enrichment-ratio.md) |
| $bact_{\text{lp,sorb}}$, $bact_{\text{p,sorb}}$ | `(1. - path_kd) * cs_soil(j)%ly(1)%path(ipath)` | Unified layer-1 pool partitioned by `path_db(ipath_db)%kd` ([kd](../../../../introduction-1/databases/pathogens.pth/kd.md) in `pathogens.pth`) |
| $\rho_b$ | `soil(j)%phys(1)%bd` | [bd](../../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` ($\text{Mg/m}^{3}$) |
| $depth_{\text{surf}}$ | `soil(j)%phys(1)%thick` | First-layer thickness derived from [dp](../../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` (mm), combined in `conv_wt` |

### Changes from SWAT 2009

* Consolidates the less-persistent and persistent bacteria pools (Equations 4:4.2.1–4:4.2.4) into a single general pathogen array loop using layer-1 mass-conversion scaling (active scaling, depletion-order, and reset discrepancies are documented under **Source Code Implementation**).

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading functions for assessment of water pollution from nonpoint sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:4.2, Eqs. 4:4.2.1–4:4.2.4, p. 293. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=318)
* Williams, J. R., and R. W. Hann. (1978). *Optimal operation of large agricultural watersheds with water quality constraints*. Texas Water Resources Institute, Technical Report No. 96.
