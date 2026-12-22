# VFS SWAT+ Model Structure

A vegetative filter strip (VFS) intercepts runoff at the edge of a hydrologic response unit (HRU). The model assigns 90% of the strip area to a section with dispersed flow and 10% to a section that can receive a disproportionate share of the field runoff. Channelized flow within the concentrated share bypasses treatment. The model assumes uniform runoff depth and constituent yield per unit drainage area across the HRU.

![Figure 6:5-4. HRU drainage and the two sections of a vegetative filter strip.](../../../../.gitbook/assets/new4.jpg)

Each section has its own effective drainage-area-to-strip-area ratio.

$$
R_1 = \frac{R(1-f_{\mathrm{con}})}{0.9} \qquad \text{6:5.1.9}
$$

where:

- $R_1$ is the drainage-area-to-strip-area ratio for the dispersed section (dimensionless).
- $R$ is the drainage area divided by total strip area (dimensionless).
- $f_{\mathrm{con}}$ is the fraction of the drainage area assigned to the concentrated section (dimensionless).

$$
R_2 = \frac{R(1-f_{\mathrm{ch}})f_{\mathrm{con}}}{0.1} \qquad \text{6:5.1.10}
$$

where:

- $R_2$ is the treated drainage-area-to-strip-area ratio for the concentrated section (dimensionless).
- $R$ is the drainage area divided by total strip area (dimensionless).
- $f_{\mathrm{ch}}$ is the fraction of concentrated flow that bypasses treatment (dimensionless).
- $f_{\mathrm{con}}$ is the fraction of the drainage area assigned to the concentrated section (dimensionless).

The bypass therefore carries the product of the two fractions of the uniformly generated load.

The section ratios scale HRU runoff depth and sediment mass per unit HRU area to the loading per unit strip area. The [runoff](empirical-model-development.md), [sediment](sediment-reduction-model.md), and [nutrient regressions](nutrient-reduction-models/README.md) estimate section removal. The HRU-wide removal percentage for each constituent is the drainage-area-weighted sum.

$$
E = (1-f_{\mathrm{con}})E_1 + (1-f_{\mathrm{ch}})f_{\mathrm{con}}E_2 \qquad \text{6:5.1.11}
$$

where:

- $E$ is the removal percentage for the entire HRU (%).
- $f_{\mathrm{con}}$ is the fraction of the drainage area assigned to the concentrated section (dimensionless).
- $E_1$ and $E_2$ are the removal percentages for the dispersed and concentrated sections (%).
- $f_{\mathrm{ch}}$ is the fraction of concentrated flow that bypasses treatment (dimensionless).

The estimated runoff retention supplies removal factors for dissolved constituents. The routine passes through the HRU runoff volume and keeps the full HRU area in the water balance. The pesticide model assumes that dissolved pesticide follows the estimated runoff retention and sorbed pesticide follows sediment retention.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:5.1.9 Dispersed section ratio | $R_1 = \frac{R(1-f_{\mathrm{con}})}{0.9}$ | **Direct**. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L107) uses explicit drainage and strip areas. The bypass has zero removal, while the divisor for the weighted removal remains the full HRU area. |
| 6:5.1.10 Concentrated section ratio | $R_2 = \frac{R(1-f_{\mathrm{ch}})f_{\mathrm{con}}}{0.1}$ | **Direct**. The bypass fraction reduces the treated source area. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L90-L99) |
| 6:5.1.11 HRU-wide removal | $E = (1-f_{\mathrm{con}})E_1 + (1-f_{\mathrm{ch}})f_{\mathrm{con}}E_2$ | **Direct**. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L135) weights and applies sediment removal and computes the runoff retention estimate without debiting runoff. The nutrient and pesticide branches use the same weighting principle. |
| Organic nitrogen, nitrate, and particulate phosphorus | Not an equation | **Direct**. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L218) applies separate empirical reductions to organic nitrogen, surface nitrate and the two mineral and one organic sediment-associated phosphorus pools. |
| Soluble phosphorus | Not an equation | **Modified**. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L231) assigns the concentrated-section soluble-P regression to `remove21` but uses `remove2` in the weighted result. The concentrated section therefore uses the preceding particulate-P estimate. This is a suspected bug in the current SWAT+ source. |
| Total sediment and particle-size classes | Not an equation | **Modified**. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L132-L174) reduces the total first, then computes the trapped mass from the already reduced yield. If the fraction removed is positive, this understates the class deduction relative to the total deduction. At 100% bulk removal the calculated class deduction is zero. This is a suspected bug in the current SWAT+ source. |
| Pesticide partition and soil return | Not an equation | **Modified**. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L238-L246) returns the initially trapped dissolved and sorbed masses to surface soil, then applies both reductions again to the remaining export. The second deduction lacks a corresponding soil credit. This is a suspected mass-balance bug in the current SWAT+ source. |
| Bacteria trapping | Not an equation | **Not implemented**. The strip has no bacteria or pathogen removal branch. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L582-L587) calls pathogen routines separately. |
| Runoff gate and bounds | Not an equation | **Code-only safeguard**. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) sets the runoff gate, and [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L130) shows the percentage bounds. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L68) permits a zero area ratio even with a positive enable flag. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L93-L107) divides by that ratio without a guard, a suspected bug in the current SWAT+ source. |

[scen_read_filtstrip.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_filtstrip.f90#L38-L47) reads the structural practice record. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122) matches its name and [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L68) copies and bounds the settings. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L598-L616) applies the strip after sediment and nutrient lagging and before the grassed waterway when both practices are assigned. [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L22-L28) connects the resolved practice records to the HRU.

Inputs and state used on this page:

- Strip record selection: `vfs` matched to `filterstrip.str` record name. Input: [vfs](../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md), [name](../../../../introduction-1/structural-practices/filterstrip.str/name_fsdb.md)
- Active flag: `vfsi` (positive enables HRU call). Input: [flag](../../../../introduction-1/structural-practices/filterstrip.str/flag.md)
- Surface hydraulic conductivity: `soil(j)%phys(1)%k` (mm/h). Input: [soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md)

#### Drainage partition and pollutant removal

[`structure_set_parms.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L68) copies the record and bounds its settings:

```fortran
      case ("fstrip")
        hru(j)%lumv%vfsi = filtstrip_db(istr)%vfsi
        hru(j)%lumv%vfsratio = filtstrip_db(istr)%vfsratio
        hru(j)%lumv%vfscon = filtstrip_db(istr)%vfscon
        hru(j)%lumv%vfsch = filtstrip_db(istr)%vfsch

        !! Set some defaults if needed
        if (hru(j)%lumv%vfsratio <= 0.) hru(j)%lumv%vfsratio = 0.
        !! minimum value for vfsratio is 0 max is 300
        if (hru(j)%lumv%vfsratio <= 0.) hru(j)%lumv%vfsratio = 0.
        if (hru(j)%lumv%vfsratio > 300) hru(j)%lumv%vfsratio = 300
        !! minimum value for vfscon is 0.1 default is 0.5 max is 0.95
        if (hru(j)%lumv%vfscon <= 0) hru(j)%lumv%vfscon = 0.5
        if (hru(j)%lumv%vfscon <= 0.1) hru(j)%lumv%vfscon = 0.1
        if (hru(j)%lumv%vfscon > 0.95) hru(j)%lumv%vfscon = 0.95
        !! minimum value for vfsch is 0 max is .95
        if (hru(j)%lumv%vfsch <= 0.) hru(j)%lumv%vfsch = 0.
        if (hru(j)%lumv%vfsch > .95) hru(j)%lumv%vfsch = .95
```

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L107)

```fortran
      !! Calculate drainage area of vfs 1 2 3 in ha
      drain_vfs1 = (1. - hru(j)%lumv%vfscon)* hru(j)%area_ha
      drain_vfs2 = ((1. - hru(j)%lumv%vfsch) * hru(j)%lumv%vfscon)* hru(j)%area_ha
      drain_vfs3 = hru(j)%lumv%vfscon * hru(j)%lumv%vfsch * hru(j)%area_ha

      !! Calculate area of vfs 1 and 2 in ha
      area_vfs1 = hru(j)%area_ha * 0.9 / hru(j)%lumv%vfsratio
      area_vfs2 = hru(j)%area_ha * 0.1 / hru(j)%lumv%vfsratio

      !!    Calculate drainage area to vfs area ratio (unitless)
      vfs_ratio1 = drain_vfs1/area_vfs1
      vfs_ratio2 = drain_vfs2/area_vfs2

      !! calculate runoff depth over buffer area in mm
      vfs_depth1 = vfs_ratio1 * surfq(j)
      vfs_depth2 = vfs_ratio2 * surfq(j)

      !! calculate sediment loading over buffer area in kg/m^2
      vfs_sed1 = (sedyld(j) / hru(j)%area_ha * 1000. * drain_vfs1) / (area_vfs1 * 10000.)
      vfs_sed2 = (sedyld(j) / hru(j)%area_ha * 1000. * drain_vfs2) / (area_vfs2 * 10000.)
```

The sediment loading conversion takes metric tons of daily HRU sediment yield to kilograms and hectares of filter area to square meters. The load-related removals apply to the sediment and nutrient variables present at the call site. The routine evaluates the regression only above 0.0001 mm of daily surface runoff and bounds individual removal estimates to 0–100%.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Overall ratio $R$ | `vfsratio` (0 if nonpositive; capped at `300`) | Input ([fld_vfs](../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md)) and setup clamp |
| Concentrated drainage fraction $f_{\mathrm{con}}$ | `vfscon` (default `0.5`, bounded `0.1–0.95`) | Input ([con_vfs](../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md)) and setup clamp |
| Channelized bypass fraction $f_{\mathrm{ch}}$ | `vfsch` (bounded `0–0.95`) | Input ([cha_q](../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md)) and setup clamp |
| $R_1$, $R_2$ | `vfs_ratio1`, `vfs_ratio2` | Drainage area divided by strip area |
| $E_1$, $E_2$, $E$ (%) | `sed_remove1`, `sed_remove2`, `sed_remove` and the matching nutrient and runoff terms | Weighted by `drain_vfs1` and `drain_vfs2` |

### Changes from SWAT 2009

The 90%/10% geometry and the use of estimated runoff retention solely for pollutant reduction carry over from SWAT 2009. SWAT+ configures the strip through a named structural practice linked from the land-use record. The current code handles pesticide trapping and surface-soil return and leaves pathogen processing to the separate HRU calls. SWAT 2009 also assigns the runoff and sediment retention to free and attached bacteria. The SWAT+ strip does not treat pathogens.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:5.1.4, Eq. 6:5.1.7–6:5.1.8 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- White MJ and Arnold JG. 2009. Development of a simplistic vegetative filter strip model for sediment and nutrient retention at the field scale. _Hydrol. Process._ 23, 1602-1616.
