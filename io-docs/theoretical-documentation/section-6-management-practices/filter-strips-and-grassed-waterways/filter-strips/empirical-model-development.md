# Empirical Model Development

The runoff reduction regression was fitted to 1,650 simulations from the Vegetative Filter Strip Model (VFSMOD) and its companion unit-hydrograph utility. The simulations represented three-hour storms of 10–100 mm, slopes of 2%, 5%, and 10%, and 11 soil textural classes. Ratios of upslope drainage area to strip area ranged from 5 to 100. The fitted relationship estimates infiltration-related retention from runoff loading and saturated hydraulic conductivity.

The runoff loading on a strip segment is the HRU runoff depth redistributed over the segment's area.

$$
R_L = Q_{\mathrm{surf}}\,D \qquad \text{6:5.1.1}
$$

where:

- $R_L$ is the runoff loading over the segment (mm).
- $Q_{\mathrm{surf}}$ is the daily surface runoff depth over the HRU (mm).
- $D$ is the drainage-to-strip area ratio of the segment (dimensionless).

For each segment, the fitted regression estimates the percentage of runoff retained.

$$
R_R = 75.8 - 10.8\ln(R_L) + 25.9\ln(K_{\mathrm{sat}}) \qquad \text{6:5.1.2}
$$

where:

- $R_R$ is the predicted runoff reduction (%).
- $R_L$ is the runoff loading over the segment (mm).
- $K_{\mathrm{sat}}$ is the saturated hydraulic conductivity (mm/h).

The natural logarithms use the numerical values in those units and require positive inputs. Retention decreases with increasing loading and increases with increasing conductivity.

The regression can yield values below zero or above 100%, so the estimate is limited to that range.

The whole-field estimate weights the two segment reductions by their contributing drainage areas, as shown in [VFS SWAT+ Model Structure](vfs-model-structure.md). The share of runoff that bypasses filtration counts as zero removal.

The segment estimates feed the sediment and dissolved-nutrient relationships. The whole-field estimate is used for dissolved pesticide retention. Both are pollutant-removal calculations, and the modeled runoff depth continues into surface routing.

![Figure 6:5-1. Comparison of the runoff regression with the VFSMOD simulations before bounding (top) and after bounding to 0–100% (bottom).](../../../../.gitbook/assets/new1.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:5.1.1 Segment runoff loading | $R_L = Q_{\mathrm{surf}}\,D$ | **Direct**. Both ratios multiply the same HRU runoff depth to give `vfs_depth1` and `vfs_depth2`. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L97-L103) |
| 6:5.1.2 Segment runoff reduction | $R_R = 75.8 - 10.8\ln(R_L) + 25.9\ln(K_{\mathrm{sat}})$ | **Direct**. Both segments use the original coefficients and the natural logarithm of the top-layer conductivity in mm/h. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L118) |
| Segment bounds and whole-HRU weighting | Not an equation | **Direct**. The code clips each regression output to 0–100% as described in SWAT 2009 and weights the results by treated contributing areas. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L120) |
| Runoff threshold | Not an equation | **Code-only safeguard**. A day with runoff of 0.0001 mm or less skips filtration. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) |
| Zero area ratio and log domain | Not an equation | **Modified**. Suspected bug. An active record can retain a zero area ratio. It then divides by zero in the strip-area calculation before evaluating the logarithms, which have no separate positive-loading guard. The output bounds are applied after evaluating the regression. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L118) |
| Use in pollutant calculations | Not an equation | **Direct**. Segment estimates feed sediment and dissolved nutrient removals. The whole-HRU estimate contributes to dissolved pesticide removal. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L132) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L202) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L220-L246) |
| Segment-2 soluble phosphorus and pesticide export | Not an equation | **Modified**. The segment-2 soluble-P estimate is calculated and discarded, and pesticide exports are reduced twice. See [Filter Strips](README.md) for both suspected bugs. |
| Deduction of estimated retained water from routed runoff | Not an equation | **Not implemented**. The water depth is used to compute loading. The retained fraction affects exported constituents and the HRU controller continues to route surface runoff. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L101-L120) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L676-L689) |

The strip record, its geometry, and the flow fractions are mapped in [VFS SWAT+ Model Structure](vfs-model-structure.md).

HRU surface runoff is shared model state. The routine uses `surfq(j)` and both calculated area ratios after the HRU controller's lagging calls. The two segment estimates use the same top-layer conductivity and are bounded separately before aggregation. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L103)

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L120)

```fortran
      surq_remove1 = 75.8-10.8 * Log(vfs_depth1) + 25.9 * Log(soil(j)%phys(1)%k)
      if (surq_remove1 > 100.) surq_remove1 = 100.
      if (surq_remove1 < 0.) surq_remove1 = 0.

      surq_remove2 = 75.8-10.8 * Log(vfs_depth2) + 25.9 * Log(soil(j)%phys(1)%k)
      if (surq_remove2 > 100.) surq_remove2 = 100.
      if (surq_remove2 < 0.) surq_remove2 = 0.

      surq_remove = (surq_remove1 * drain_vfs1 + surq_remove2 * drain_vfs2)/hru(j)%area_ha
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $R_L$ (mm) | `vfs_depth1`, `vfs_depth2` | One value for each segment |
| $Q_{\mathrm{surf}}$ (mm) | `surfq(j)` | Surface runoff of the HRU |
| $D$ | `vfs_ratio1`, `vfs_ratio2` | See [VFS SWAT+ Model Structure](vfs-model-structure.md) |
| $R_R$ (%) | `surq_remove1`, `surq_remove2` | Limited to 0–100% |
| $K_{\mathrm{sat}}$ (mm/h) | `soil(j)%phys(1)%k` | [soil\_k](../../../../introduction-1/soils/soils.sol/soil_k.md) in `soils.sol` |

### Changes from SWAT 2009

The regression is carried over with its original coefficients and 0–100% bounds. The strip area inputs now come from a named structural record, and the HRU controller applies the same regression to the loading in each segment. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L68) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L101-L120)

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:5.1.1, Eq. 6:5.1.1 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- White MJ and Arnold JG. 2009. Development of a simplistic vegetative filter strip model for sediment and nutrient retention at the field scale. _Hydrol. Process._ 23, 1602-1616.
- Chiang, L.-C., I. Chaubey, N.-M. Hong, Y.-P. Lin, and T. Huang. 2012. Implementation of BMP strategies for adaptation to climate change and land use change in a pasture-dominated watershed. _International Journal of Environmental Research and Public Health_ 9(10):3654–3684. [doi:10.3390/ijerph9103654](https://doi.org/10.3390/ijerph9103654).
- Muñoz-Carpena R, Parsons JE, Wendell GJ. 1999. Modeling hydrology and sediment transport in vegetative filter strips. _Journal of Hydrology_ 214(1999): 111-129.
- Muñoz-Carpena R, Parsons JE. 2005. VFSMOD-W _Vegetative Filter Strips Hydrology and Sediment Transport Modeling System Model Documentation and Users Manual._ University of Florida. Gainesville, FL.  Available online at: http://carpena.ifas.ufl.edu/vfsmod/doc200/vfsm-draft.pdf.
