# Bacteria Attached to Sediment in Surface Runoff

Bacteria sorbed to surface soil particles can be detached and transported with eroded sediment during surface runoff events. SWAT+ adapts the sediment-loading framework of McElroy et al. (1976) and Williams and Hann (1978):

$$bact_{\text{lp,sed}} = 0.0001\,conc_{\text{sedlpbact}}\,\frac{sed}{area_{hru}}\,\varepsilon_{\text{bact:sed}} \qquad \text{4:4.2.1}$$

$$bact_{\text{p,sed}} = 0.0001\,conc_{\text{sedpbact}}\,\frac{sed}{area_{hru}}\,\varepsilon_{\text{bact:sed}} \qquad \text{4:4.2.2}$$

where $bact_{\text{lp,sed}}$ and $bact_{\text{p,sed}}$ are less-persistent and persistent bacteria transported with sediment ($\text{\# cfu/m}^{2}$), $conc_{\text{sedlpbact}}$ and $conc_{\text{sedpbact}}$ are concentrations attached to sediment in the surface layer ($\text{\# cfu/metric ton soil}$), $sed$ is daily sediment yield (metric tons), $area_{hru}$ is HRU area (ha), and $\varepsilon_{\text{bact:sed}}$ is the bacteria enrichment ratio (dimensionless; see [Enrichment Ratio](enrichment-ratio.md)).

The concentration of bacteria sorbed to sediment in the surface soil layer is computed from the sorbed soil pool and bulk soil mass:

$$conc_{\text{sedlpbact}} = 1000\,\frac{bact_{\text{lp,sorb}}}{\rho_b\,depth_{\text{surf}}} \qquad \text{4:4.2.3}$$

$$conc_{\text{sedpbact}} = 1000\,\frac{bact_{\text{p,sorb}}}{\rho_b\,depth_{\text{surf}}} \qquad \text{4:4.2.4}$$

where $bact_{\text{lp,sorb}}$ and $bact_{\text{p,sorb}}$ are less-persistent and persistent bacteria sorbed to surface soil ($\text{\# cfu/m}^{2}$), $\rho_b$ is first-layer bulk density ($\text{Mg/m}^{3}$), and $depth_{\text{surf}}$ is the surface soil layer thickness ($\text{mm}$, $10\,\text{mm}$ in SWAT 2009).

### Source Code Implementation

**Classification: Modified implementation (unified pathogen array, `conv_wt` soil mass, and prior layer-1 depletion).**

Inside [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L34-L38), whenever `enratio > 0.` (gated at line 33; see [Enrichment Ratio](enrichment-ratio.md)), SWAT+ computes the sediment-attached pathogen concentration `cpath`, multiplies by sediment yield per unit area, caps by the remaining layer-1 pool, and updates `cs_soil(j)%ly(1)%path(ipath)`:

```fortran
          cpath = (1. - path_kd) * cs_soil(j)%ly(1)%path(ipath) * enratio / soil(j)%phys(1)%conv_wt
          hpath_bal(j)%path(ipath)%sed = .0001 * cpath * sedyld(j) / (hru(j)%area_ha + 1.e-6)
          hpath_bal(j)%path(ipath)%sed = Min(hpath_bal(j)%path(ipath)%sed, cs_soil(j)%ly(1)%path(ipath))
          cs_soil(j)%ly(1)%path(ipath) = cs_soil(j)%ly(1)%path(ipath) - hpath_bal(j)%path(ipath)%sed
        end if
```

By source reading:

- Line 34 multiplies by `(1. - path_kd)` and divides by `soil(j)%phys(1)%conv_wt` (`(100. / (bd * d))` scaling factor, inverse of converting `kg/ha` vs `t/m^3 * mm`).
- Because lines 29–30 already subtract the entire remaining layer-1 pathogen pool into `surq`, `cs_soil(j)%ly(1)%path(ipath)` enters line 34 equal to `0.`, and `hpath_bal(j)%path(ipath)%sed` is never reset to `0.` on non-erosion days (`enratio <= 0.`).

Table: SWAT+ input variables that pertain to sediment-attached bacteria transport.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Pathogen sorption parameter | `path_kd = path_db(ipath_db)%kd` | [kd](../../../../introduction-1/databases/pathogens.pth/kd.md) in `pathogens.pth` |
| $\rho_b$ ($\text{Mg/m}^{3}$) | `soil(j)%phys(1)%bd` | [bd](../../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| Surface soil conversion factor | `soil(j)%phys(1)%conv_wt` | Computed as `100. / (bd * d)` during soil initialization |
| $\varepsilon_{\text{bact:sed}}$ | `enratio` | [Enrichment Ratio](enrichment-ratio.md) |
| Sediment-bound pathogen load ($\text{\# cfu/m}^{2}$) | `hpath_bal(j)%path(ipath)%sed` | Calculated in `path_ls_runoff` |

### Related literature

Sediment-bound bacteria equations follow McElroy et al. (1976), Williams and Hann (1978), and SWAT 2009 (Neitsch et al., 2011).

### Changes from SWAT 2009

- Consolidates less-persistent and persistent bacteria pools into the general `cs_db%num_paths` array using `(1. - path_kd)` partitioning against full layer-1 `conv_wt` rather than a 10 mm slice.
- Computes `%sed` inside `if (enratio > 0.)` without daily zeroing and after `%surq` extraction has already emptied layer 1.
