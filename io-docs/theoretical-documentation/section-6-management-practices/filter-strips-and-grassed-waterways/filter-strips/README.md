# Filter Strips

A vegetative filter strip intercepts runoff from an upslope drainage area. Vegetation slows the flow and promotes settling, while infiltration influences the transport of dissolved constituents. A given runoff volume produces deeper loading when it spreads over a smaller strip area. The model divides the strip into a broad section occupying 90% of its area and a heavily loaded section occupying the remaining 10%. A fully channelized share of the concentrated flow bypasses treatment.

Under the assumption of uniform runoff generation across the contributing field, the fraction of runoff assigned to each treated segment is also the fraction of field area contributing to it. For the broad section, the ratio of contributing area to strip area is

$$
D_1 = D\frac{1-f_{\mathrm{con}}}{0.9} \qquad \text{6:5.1.7}
$$

where $D_1$ is the broad section's drainage-to-strip area ratio (dimensionless), $D$ is the whole-field drainage-to-strip area ratio (dimensionless), and $f_{\mathrm{con}}$ is the fraction of field runoff directed toward the heavily loaded 10% of the strip (dimensionless).

For the heavily loaded section, the corresponding ratio excludes the fully channelized share.

$$
D_2 = D\frac{(1-f_{\mathrm{ch}})f_{\mathrm{con}}}{0.1} \qquad \text{6:5.1.8}
$$

where $D_2$ is the heavily loaded section's drainage-to-strip area ratio (dimensionless), $D$ is the whole-field drainage-to-strip area ratio (dimensionless), $f_{\mathrm{con}}$ is the fraction of field runoff directed toward the heavily loaded 10% (dimensionless), and $f_{\mathrm{ch}}$ is the fully channelized fraction of that concentrated runoff (dimensionless).

The two segments receive separate runoff and sediment loadings. Their estimated removal efficiencies are weighted by each segment's contributing area over the whole field, so the bypass contributes zero removal. See [Empirical Model Development](empirical-model-development.md), the [Sediment Reduction Model](sediment-reduction-model.md), and [Nutrient Reduction Models](nutrient-reduction-models/README.md).

### Source Code Implementation

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Initial filter-strip record pointer | `vfs` record lookup | Input ([vfs](../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md)) via [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122), [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L22-L24) |
| Active flag | `vfsi` | Input ([flag](../../../../introduction-1/structural-practices/filterstrip.str/flag.md)) via [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L55), [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) |
| Whole-field ratio $D$ | `vfsratio` (capped at `300`, floored at `0`) | Input ([fld_vfs](../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md)) via [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L52-L61) |
| Concentrated-flow fraction $f_{\mathrm{con}}$ | `vfscon` (default `0.5`, bounded `0.1–0.95`) | Input ([con_vfs](../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md)) via [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L62-L65) |
| Channelized bypass fraction $f_{\mathrm{ch}}$ | `vfsch` (bounded `0–0.95`) | Input ([cha_q](../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md)) via [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L66-L68) |
| Decision-table strip installation | `act_typ = "fstrip_install"`, `file_pointer` | Input ([act_typ](../../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [fp](../../../../introduction-1/decision-tables/lum.dtl/fp.md)) via [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1183-L1197) |

#### Contributing areas and delivered loads

The code computes each area explicitly. Dividing the first and second contributing areas by their corresponding strip areas gives equations 6:5.1.7 and 6:5.1.8. The bypass is the product of `vfscon` and `vfsch` times the HRU area. Its effect enters through the reduced contributing area for segment 2 and the full-HRU denominator in the weighted reductions. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L89-L103) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L132)

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L89-L99)

```fortran
      drain_vfs1 = (1. - hru(j)%lumv%vfscon)* hru(j)%area_ha
      drain_vfs2 = ((1. - hru(j)%lumv%vfsch) * hru(j)%lumv%vfscon)* hru(j)%area_ha
      drain_vfs3 = hru(j)%lumv%vfscon * hru(j)%lumv%vfsch * hru(j)%area_ha

      !! Calculate area of vfs 1 and 2 in ha
      area_vfs1 = hru(j)%area_ha * 0.9 / hru(j)%lumv%vfsratio
      area_vfs2 = hru(j)%area_ha * 0.1 / hru(j)%lumv%vfsratio

      !!    Calculate drainage area to vfs area ratio (unitless)
      vfs_ratio1 = drain_vfs1/area_vfs1
      vfs_ratio2 = drain_vfs2/area_vfs2
```

The daily HRU controller calls the strip after surface storage, using shared HRU arrays for runoff, released sediment, and nutrients. The strip adjusts loads in place. The HRU output then reads those loads and the surface runoff depth remains available for routing. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L28-L31) [stor_surfstor.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L95-L99) [stor_surfstor.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L196-L201) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L676-L689) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L877-L884)

#### Equation-to-code status

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| 6:5.1.7, broad segment | Direct | The drainage-area and strip-area calculations give `vfs_ratio1`. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L89-L98) |
| 6:5.1.8, heavily loaded segment | Direct | The bypass fraction reduces the treated source area used to compute `vfs_ratio2`. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L90-L99) |
| Whole-field weighting | Direct | The two segment estimates are weighted by treated source area and divided by the full HRU area. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L116-L132) |
| Concentration and bypass input bounds | Code-only safeguard | The setter bounds both fractions and replaces a nonpositive concentration fraction with 0.5. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L62-L68) |
| Active strip with zero whole-field ratio | Modified | Suspected bug. The setter allows the ratio to be zero while preserving a positive flag. On a day above the runoff threshold, both strip area calculations divide by zero. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L99) |
| Particulate phosphorus and soluble phosphorus | Modified | Suspected bug for soluble phosphorus. Segment 2 writes its soluble-P estimate to `remove21`, yet the weighted loss uses `remove2`, which still holds particulate-P removal. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L231) |
| Bulk sediment and size classes | Modified | Suspected bug. The deposited mass deducted from size classes is computed from the already-reduced total sediment yield. For partial removal this deducts less than the amount removed from the total. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L132-L145) |
| Transported pesticide | Modified | Suspected bug. The strip returns the initially captured pesticide to the top soil layer, then applies the retention factors a second time to the runoff and sediment exports. The second deduction has no matching soil addition. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L238-L246) |

### Changes from SWAT 2009

The original two-segment ratios and weighted retention are still used. The activation flag and the three area and flow controls now come from the named structural record. Both versions use calculated runoff retention to estimate constituent retention and continue routing the water. [Neitsch et al. (2011), SWAT 2009 theoretical documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=447) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L68) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L132) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L676-L689)

### Related literature

- [Neitsch et al. (2011), SWAT 2009 theoretical documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=447), printed pp. 419–421, gives equations 6:5.1.7 and 6:5.1.8 and describes the channelized bypass. Listed in the [theory bibliography](../../../references.md).
- [White and Arnold (2009)](https://doi.org/10.1002/hyp.7291) describes the field-scale partition. Listed in the [theory bibliography](../../../references.md).
- Implementation safeguard: The setter's concentration and bypass bounds apply before the area split. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L62-L68)
