# VFS SWAT+ Model Structure

A vegetative filter strip (VFS) intercepts runoff at the edge of a hydrologic response unit (HRU). The model partitions total strip area into two segments: Section 1 (90% of strip area) receives dispersed flow from the remainder of the field, while Section 2 (10% of strip area) receives concentrated flow from 25–75 percent of the field area. A user-specified fraction of flow entering Section 2 is treated as fully channelized and bypasses the strip with zero pollutant removal. Runoff, sediment, and nutrient loadings are assumed to be generated uniformly per unit area across the HRU.

![Figure 6:5-4. Schematic of HRU drainage to a two-section vegetative filter strip: dispersed flow arrows reach the flanking Section 1 strips (90% of strip area) while a funnel-shaped boundary directs 25–75% of field area runoff toward the central Section 2 strip (10% of strip area).](../../../../.gitbook/assets/new4.jpg)

Each treated segment has its own effective drainage-area-to-strip-area ratio:

$$
R_1 = \frac{R(1 - f_{\mathrm{con}})}{0.9} \qquad \text{6:5.1.7}
$$

where:

* $R_1$ is the drainage-area-to-strip-area ratio for Section 1 (dimensionless),
* $R$ is the overall HRU drainage area divided by total filter-strip area (dimensionless), and
* $f_{\mathrm{con}}$ is the fraction of field drainage area directed to Section 2 (dimensionless).

$$
R_2 = \frac{R(1 - f_{\mathrm{ch}}) f_{\mathrm{con}}}{0.1} \qquad \text{6:5.1.8}
$$

where:

* $R_2$ is the treated drainage-area-to-strip-area ratio for Section 2 (dimensionless),
* $R$ is the overall HRU drainage-area-to-strip-area ratio (dimensionless),
* $f_{\mathrm{ch}}$ is the fraction of Section 2 flow that is fully channelized bypass (dimensionless), and
* $f_{\mathrm{con}}$ is the fraction of field drainage area directed to Section 2 (dimensionless).

Thus, the channelized bypass delivers the product $f_{\mathrm{con}} f_{\mathrm{ch}}$ of the HRU's uniformly generated load directly downstream without attenuation. Multiplying $R_1$ and $R_2$ by HRU runoff depth and sediment yield per unit area gives the segment loadings entered into the [runoff](empirical-model-development.md), [sediment](sediment-reduction-model.md), and [nutrient regressions](nutrient-reduction-models/README.md). Combining the two treated segments over the full HRU area yields the HRU-wide percentage reduction for each constituent:

$$
E = (1 - f_{\mathrm{con}}) E_1 + (1 - f_{\mathrm{ch}}) f_{\mathrm{con}} E_2
$$

where:

* $E$ is the HRU-wide pollutant reduction percentage (%),
* $E_1$ and $E_2$ are the bounded reduction percentages for Sections 1 and 2 (%),
* $f_{\mathrm{con}}$ is the concentrated drainage fraction (dimensionless), and
* $f_{\mathrm{ch}}$ is the channelized fraction of Section 2 flow (dimensionless).

Because predicting a VFS hydrologic budget and subtracting strip area from the HRU are beyond the scope of this empirical module, estimated runoff retention is used strictly to compute constituent trapping; the HRU runoff volume and area remain unchanged in the water balance. Due to limited measured data, pesticides and bacteria follow partitioning assumptions: dissolved pesticides and free bacteria track estimated runoff retention, whereas sediment-sorbed pesticides and attached bacteria track sediment retention.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Segment drainage ratios $R_1$, $R_2$ | 6:5.1.7, 6:5.1.8 | Direct in [`smp_filter.f90#L88-L107`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L107) via explicit `drain_vfs1..3` and `area_vfs1..2`. |
| HRU-weighted removal and runoff pass-through | Unnumbered $E$ | Direct in [`smp_filter.f90#L112-L135`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L135): `surq_remove` never reduces `surfq(j)`. |
| Organic N, nitrate, and particulate P | 6:5.1.3–6:5.1.5 | Direct (with unrounded `0.903` for particulate P) in [`smp_filter.f90#L179-L218`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L218). |
| Soluble P segment 2 carryover | 6:5.1.6 | Modified (suspected defect): [`smp_filter.f90#L226-L231`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L226-L231) assigns `remove21` and leaves stale particulate-P `remove2` active. |
| Sediment particle-size deductions | Modified | Suspected defect in [`smp_filter.f90#L134-L174`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L134-L174): computes `sedtrap` after reducing `sedyld(j)`. |
| Pesticide trapping and soil return | Modified | Suspected mass-balance defect in [`smp_filter.f90#L238-L246`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L238-L246): deducts trapped mass twice while crediting soil layer 1 only once. |
| Bacteria trapping | Not implemented | No bacteria branch exists in `smp_filter`; pathogens run separately at [`hru_control.f90#L583-L587`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L583-L587). |
| Riparian buffer call (`smp_buffer`) | Code-only safeguard | Inactive legacy branch: [`hru_control.f90#L610`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L610) checks `filterw(j) > 0.`, but `filterw` is only allocated/zeroed to `0.` ([`allocate_parms.f90#L88`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L88), [`zero0.f90#L39`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero0.f90#L39)) and never assigned. |
| Runoff gate, bounds, and zero `vfsratio` | Code-only safeguard | Requires `surfq(j) > .0001` mm ([`smp_filter.f90#L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L84)) and clamps outputs to `[0., 100.]`; active `vfsratio = 0.` divides by zero at `#L94-L95` (suspected defect). |

#### Configuration and drainage partition

Filter-strip records are read in [`scen_read_filtstrip.f90#L38-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_filtstrip.f90#L38-L48), matched by land use in [`landuse_read.f90#L115-L122`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122), linked in [`structure_init.f90#L22-L24`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L22-L24), and clamped in [`structure_set_parms.f90#L51-L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L68). In [`hru_control.f90#L607-L616`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L616), the filter strip runs after surface lagging and before any grassed waterway. Inside `smp_filter`, drainage areas, strip areas, ratios, runoff depths (mm), and sediment loadings (kg/m², converting `sedyld` from metric tons to kilograms and hectares to square meters) are computed directly:

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L107)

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

#### Pesticide removal and soil return

For pesticides, `smp_filter` subtracts trapped runoff and sediment fractions and returns them to soil layer 1, then multiplies both export pools by the remaining fraction a second time without returning the second deduction to soil:

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L238-L246)

```fortran
      do k = 1, cs_db%num_pests
        filt_surq = hpestb_d(j)%pest(k)%surq * (surq_remove / 100.)
        filt_sed  = hpestb_d(j)%pest(k)%sed  * (sed_remove / 100.)
        hpestb_d(j)%pest(k)%surq = hpestb_d(j)%pest(k)%surq - filt_surq
        hpestb_d(j)%pest(k)%sed  = hpestb_d(j)%pest(k)%sed  - filt_sed
        cs_soil(j)%ly(1)%pest(k) = cs_soil(j)%ly(1)%pest(k) + filt_surq + filt_sed
        hpestb_d(j)%pest(k)%surq = hpestb_d(j)%pest(k)%surq * (1. - surq_remove / 100.)
        hpestb_d(j)%pest(k)%sed = hpestb_d(j)%pest(k)%sed * (1. - sed_remove / 100.)
      end do
```

All suspected defects noted above—`remove21` carryover, `sedtrap` ordering, double pesticide removal, and active `vfsratio = 0.` division by zero—are recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Strip record selection | `vfs` matched to `name` | Input ([vfs](../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md), [name](../../../../introduction-1/structural-practices/filterstrip.str/name_fsdb.md)) |
| Active flag | `vfsi` | Input ([flag](../../../../introduction-1/structural-practices/filterstrip.str/flag.md)) |
| Overall ratio $R$ | `vfsratio` (`0–300`) | Input ([fld_vfs](../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md)) |
| Concentrated drainage fraction $f_{\mathrm{con}}$ | `vfscon` (default `0.5`, clamped `0.1–0.95`) | Input ([con_vfs](../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md)) |
| Channelized bypass fraction $f_{\mathrm{ch}}$ | `vfsch` (clamped `0–0.95`) | Input ([cha_q](../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md)) |
| Surface hydraulic conductivity | `soil(j)%phys(1)%k` (mm/h) | Input ([soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md)) |

### Changes from SWAT 2009

* SWAT+ preserves the 90%/10% two-section geometry, Eqs. 6:5.1.7–6:5.1.8, and runoff pass-through without reducing HRU runoff volume or area.
* Parameters are supplied through named structural practice records referenced by land use rather than HRU-level inputs.
* The filter-strip routine adds return of trapped pesticide mass to the surface soil layer and omits an internal bacteria-trapping branch (pathogens execute in separate HRU routines).

### Related literature

* Neitsch et al. (2011), Section 6:5.1.4, Eqs. 6:5.1.7–6:5.1.8, and Figure 6:5-4, pp. 419–421. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 419–421](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=446).
* White and Arnold (2009) developed the two-section vegetative filter strip model (included in the [theory references](../../../references.md)).
