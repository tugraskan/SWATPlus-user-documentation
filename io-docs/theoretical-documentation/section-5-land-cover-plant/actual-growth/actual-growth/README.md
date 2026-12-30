# Actual Growth

The plant growth factor quantifies the fraction of potential growth achieved on a given day. SWAT+ takes it from the most limiting of the day's stresses:

$$\gamma_{\text{reg}} = 1 - \max\left(wstrs,\,tstrs,\,nstrs,\,pstrs,\,astrs,\,sstrs\right) \qquad \text{5:3.2.1}$$

where:

- $\gamma_{\text{reg}}$ is the plant growth factor (0.0–1.0).
- $wstrs$ is the water stress for the day.
- $tstrs$ is the temperature stress for the day.
- $nstrs$ is the nitrogen stress for the day, after allowing for the day's uptake.
- $pstrs$ is the phosphorus stress for the day.
- $astrs$ is the aeration stress for the day.
- $sstrs$ is the salinity stress for the day.

Each stress is described under [Growth Constraints](../growth-constraints/README.md).

Salinity can instead be applied as a further reduction after the other stresses:

$$\gamma_{\text{reg}} = \left[1 - \max\left(wstrs,\,tstrs,\,nstrs,\,pstrs,\,astrs\right)\right]\left(1 - sstrs\right) \qquad \text{5:3.2.2}$$

where:

- $\gamma_{\text{reg}}$ is the plant growth factor (0.0–1.0).
- $wstrs$, $tstrs$, $nstrs$, $pstrs$, and $astrs$ are the water, temperature, nitrogen, phosphorus, and aeration stresses.
- $sstrs$ is the salinity stress.

### Biomass

The potential biomass increase predicted with equation 5:2.1.2 is reduced by the growth factor:

$$\Delta bio_{\text{act}} = \Delta bio \cdot \gamma_{\text{reg}} \qquad \text{5:3.2.3}$$

where:

- $\Delta bio_{\text{act}}$ is the actual increase in total plant biomass on a given day (kg/ha).
- $\Delta bio$ is the potential increase in total plant biomass on a given day (kg/ha).
- $\gamma_{\text{reg}}$ is the plant growth factor.

The potential increase is described under [Biomass Production](../../optimal-growth/potential-growth/biomass-production/README.md).

### Leaf Area

The leaf area added on a given day is reduced by water stress only:

$$\Delta LAI_{\text{act},i} = \Delta LAI_i\,\sqrt{1 - wstrs} \qquad \text{5:3.2.4}$$

where:

- $\Delta LAI_{\text{act},i}$ is the leaf area added on day $i$ after water stress.
- $\Delta LAI_i$ is the potential leaf area added on day $i$.
- $wstrs$ is the water stress for the day.

The potential increase, and the sharing of leaf area between plants, are described under [Canopy Cover and Height](../../optimal-growth/potential-growth/canopy-cover-and-height.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Growth factor | 5:3.2.1 | Aeration and salinity stresses added. |
| Salinity applied last | 5:3.2.2 | New in SWAT+. |
| Biomass | 5:3.2.3 | Same. |
| Leaf area | 5:3.2.4 | Uses water stress only, not the growth factor. |

SWAT+ stores each stress as one minus its value, so taking the smallest stored value is the same as taking the largest stress. The growth factor and the biomass increase are calculated in [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L128-L144):

```fortran
          if(salt_effect == 1) then !salinity stress applied after other stresses
            pcom(j)%plstr(ipl)%reg = Min(pcom(j)%plstr(ipl)%strsw, pcom(j)%plstr(ipl)%strst,      &
                                         pcom(j)%plstr(ipl)%strsn, pcom(j)%plstr(ipl)%strsp,      &
                                         pcom(j)%plstr(ipl)%strsa)
            !! reduce predicted biomass due to salt stress on plant (rtb salt)
            if(cs_db%num_salts > 0) then
              pcom(j)%plstr(ipl)%reg = pcom(j)%plstr(ipl)%reg * pcom(j)%plstr(ipl)%strss
            endif
          else
            pcom(j)%plstr(ipl)%reg = Min(pcom(j)%plstr(ipl)%strsw, pcom(j)%plstr(ipl)%strst,      &
                                         pcom(j)%plstr(ipl)%strsn, pcom(j)%plstr(ipl)%strsp,      &
                                         pcom(j)%plstr(ipl)%strsa, pcom(j)%plstr(ipl)%strss)
          endif
          if (pcom(j)%plstr(ipl)%reg < 0.) pcom(j)%plstr(ipl)%reg = 0.
          if (pcom(j)%plstr(ipl)%reg > 1.) pcom(j)%plstr(ipl)%reg = 1.

          pl_mass_up%m = bioday * pcom(j)%plstr(ipl)%reg
```

The second equation is used when the `salt_plants` file sets salinity to be applied after the other stresses. Otherwise, including by default, the first is used.

Leaf area uses the water stress factor alone, in [`pl_leaf_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L142):

```fortran
            deltalai = ff * laimax * (1.0 - Exp(5.0 * (pcom(j)%plg(ipl)%lai - laimax))) * Sqrt(pcom(j)%plstr(ipl)%strsw)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\gamma_{\text{reg}}$ | `pcom(j)%plstr(ipl)%reg` | Calculated in `pl_biomass_gro` |
| $wstrs$, $tstrs$, $astrs$ | `1 - strsw`, `1 - strst`, `1 - strsa` | [Water](../growth-constraints/water-stress.md), [temperature](../growth-constraints/temperature-stress.md), and [aeration](../growth-constraints/aeration-stress.md) stress pages |
| $nstrs$, $pstrs$ | `1 - strsn`, `1 - strsp` | [Nitrogen](../growth-constraints/nitrogen-stress.md) and [phosphorus](../growth-constraints/phosphorus-stress.md) stress pages |
| $sstrs$ | `1 - strss` | [Salinity Stress](../growth-constraints/salinity-stress.md) |
| $\Delta bio$ | `bioday` | Potential biomass increase |
| $\Delta bio_{\text{act}}$ | `pl_mass_up%m` | Calculated in `pl_biomass_gro` |
| $\Delta LAI_i$, $\Delta LAI_{\text{act},i}$ | `deltalai` | Before and after the water stress factor |

### Changes from SWAT 2009

- Aeration and salinity stresses are included in the growth factor, and salinity can be applied last.
- Leaf area is reduced by water stress only, instead of by the growth factor.
- The biomass target override is not available. See [Biomass Override](biomass-override.md).

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.2, equations 5:3.2.1–5:3.2.3, p. 350. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=376)
