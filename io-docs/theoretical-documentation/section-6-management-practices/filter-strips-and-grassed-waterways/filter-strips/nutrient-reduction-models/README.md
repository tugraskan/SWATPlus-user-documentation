# Nutrient Reduction Models

Vegetative filter strips retain nutrients when sediment settles, when runoff infiltrates, and when nutrients are adsorbed onto vegetation, surface residues or soil. The regressions use field observations to estimate nutrient retention from either sediment or runoff reduction. Sediment reduction predicts retention of organic nitrogen and particulate phosphorus. Runoff reduction predicts retention of surface runoff nitrate and soluble phosphorus.

The model evaluates each regression for the lightly loaded and concentrated segments. With uniform loading over the hydrologic response unit (HRU), each segment's share of the incoming load is proportional to its contributing drainage area. The channelized bypass contributes no removal.

$$
R_{\text{HRU}} = \frac{A_1 R_1 + A_2 R_2}{A_{\text{HRU}}}
$$

where:

- $R_{\text{HRU}}$ is the HRU-wide reduction for the nutrient form (%).
- $A_1$ and $A_2$ are the contributing drainage areas of the two treated segments (ha).
- $R_1$ and $R_2$ are the predicted reductions for the nutrient form in those segments (%).
- $A_{\text{HRU}}$ is the total HRU area including the drainage area of channelized bypass flow (ha).

### Source Code Implementation

The filter acts after surface lagging when the strip flag is positive and surface runoff exceeds 0.0001 mm. Top-layer conductivity and segment runoff depth drive the runoff regressions, and the sediment equation takes the bounded runoff reduction for each segment. The filter then applies separate reductions to the nutrient loads. It leaves runoff volume unchanged. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L598-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L130) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L231)

The particulate phosphorus reduction scales all three sediment-bound phosphorus pools carried with the load. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L215-L218)

```fortran
      partP_remove = (remove1 * drain_vfs1 + remove2 * drain_vfs2)/hru(j)%area_ha
      sedminpa(j) = sedminpa(j) * (1. - partP_remove / 100.)
      sedminps(j) = sedminps(j) * (1. - partP_remove / 100.)
      sedorgp(j) = sedorgp(j) * (1. - partP_remove / 100.)
```

**Suspected bug in 43ce5456.** The soluble phosphorus calculation for segment 2 assigns its regression result to `remove21` but bounds and averages `remove2`, which still holds the segment's particulate phosphorus removal. Segment 1 uses its soluble phosphorus regression. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L231)

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L226-L231)

```fortran
      remove21 = 29.3 + 0.51 * surq_remove2
      if (remove2 > 100.) remove2 = 100.
      if (remove2 < 0.) remove2 = 0.

      solp_remove = (remove1 * drain_vfs1 + remove2 * drain_vfs2)/hru(j)%area_ha
      surqsolp(j) = surqsolp(j) * (1. - solp_remove / 100.)
```

**Suspected bug in 43ce5456.** An enabled strip can retain a zero field-to-strip area ratio. The segment areas divide by that ratio and the resulting segment runoff depths feed the logarithms. The runoff-depth threshold checks HRU runoff only. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L118)

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [vfs](../../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md) | Looks up the named strip record. The strip reader loads its fields in record order, and initialization copies the matched values to the HRU. [scen_read_filtstrip.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_filtstrip.f90#L38-L46) [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122) [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L22-L24) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L55) |
| [flag](../../../../../introduction-1/structural-practices/filterstrip.str/flag.md) | A positive value enables the filter routine for the HRU. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) |
| [fld\_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md) | Field-to-strip area ratio. Setup sets nonpositive values to zero and caps the ratio at 300. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L53-L61) |
| [con\_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md) | Fraction draining toward the concentrated segment. Setup substitutes 0.5 for nonpositive values and bounds the result to 0.1–0.95. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L62-L65) |
| [cha\_q](../../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md) | Fraction of concentrated flow that bypasses treatment. Setup bounds it to 0–0.95. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L66-L68) |
| [soil\_k](../../../../../introduction-1/soils/soils.sol/soil_k.md) | The active top soil layer's saturated hydraulic conductivity enters the runoff reduction for each segment. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L109-L118) |

#### Equation-to-code status at 43ce5456

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| [Total nitrogen fit, 6:5.1.3](total-nitrogen.md) | Direct | The power law is evaluated twice and the weighted removal scales organic nitrogen. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L188) |
| [Nitrate nitrogen, 6:5.1.4](nitrate-nitrogen.md) | Direct | Both regressions use the local runoff reduction. The weighted percent scales surface runoff nitrate. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L202) |
| [Particulate phosphorus, 6:5.1.5](total-phosphorus.md) | Modified | Both segments use 0.903 times sediment reduction. SWAT 2009 prints 0.90. The weighted percent scales organic P and active and stable mineral P. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L218) |
| [Soluble phosphorus, 6:5.1.6](soluble-phosphorus.md), segment 1 | Direct | Uses the segment 1 runoff reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L224) |
| Soluble phosphorus weighted reduction, segment 2 | Modified | The soluble regression result is computed but unused. The weighted reduction uses the particulate phosphorus result for segment 2. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L231) |
| HRU area weighting and bypass | Direct | Each treated segment contributes its reduction times its drainage-area share. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L187-L188) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L201-L202) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L215-L218) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L230-L231) |
| Runoff threshold and 0–100% segment caps | Code-only safeguard | The threshold gates treatment. The organic N, nitrate, particulate P and segment 1 soluble P predictions are bounded. The bounds in the segment 2 soluble P block act on the reused particulate value. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L231) |
| Zero area ratio with the strip enabled | Modified | Setup permits zero and the area calculations then divide by it. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L93-L103) |
| Direct reduction of runoff volume by this filter | Not implemented | The runoff prediction drives constituent retention. The nutrient block updates the individual loads. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L109-L132) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L231) |

### Changes from SWAT 2009

The original regressions already applied the total nitrogen fit to particulate nitrogen and the total phosphorus fit to particulate phosphorus. SWAT+ retains that division, with separate surface runoff nitrate and soluble phosphorus calculations. The pinned code uses 0.903 for the particulate phosphorus slope and has the segment 2 soluble phosphorus assignment issue described above. [SWAT 2009 theory, pp. 416–419](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=443)

### Related literature

- **Tier B (Secondary checked).** Neitsch et al. (2011) reproduces the four nutrient regressions and describes the use of runoff reduction as a predictor. [SWAT 2009 theory, pp. 416–419 and 421](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=443)
- **Tier C (Inherited).** White and Arnold (2009) developed the nutrient regressions for the field-scale filter strip. Barfield et al. (1998) provides background on nutrient retention mechanisms. [References](../../../../references.md)
- **Tier E (Code-only safeguard).** The minimum daily runoff threshold and the explicit nutrient percent bounds are shown in the pinned implementation. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L231)
