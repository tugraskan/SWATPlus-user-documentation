# Biomass Override

In SWAT 2009, an optional user-specified target biomass could replace the effect of stress, so that biomass approached the target value during the season (Neitsch et al., 2011):

$$
\Delta bio_{\text{act}} = \Delta bio_i \cdot \frac{bio_{\text{trg}} - bio_{i-1}}{bio_{\text{trg}}} \qquad \text{5:3.2.4}
$$

where:

- $\Delta bio_{\text{act}}$ is actual biomass increase on day $i$ ($\text{kg/ha}$).
- $\Delta bio_i$ is potential biomass increase on day $i$ ($\text{kg/ha}$).
- $bio_{\text{trg}}$ is user-specified target biomass ($\text{kg/ha}$).
- $bio_{i-1}$ is total accumulated plant biomass on day $i - 1$ ($\text{kg/ha}$).

In SWAT+, the target biomass override and Equation 5:3.2.4 are **not implemented**. Daily plant growth cannot be forced to a user-specified annual target via management schedules, although environmental stress can still be disabled using the basin no-stress option. Instead of target-biomass scaling, SWAT+ dispatches stress-scaled daily growth into roots, seeds/fruit, leaves, and stems by maintaining optimal organ mass fractions sequentially.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:3.2.4 Biomass override | $\Delta bio_{\text{act}} = \Delta bio_i \cdot \frac{bio_{\text{trg}} - bio_{i-1}}{bio_{\text{trg}}}$ | **Not implemented**: no target biomass variable exists |

Searching the entire SWAT+ source confirms no `bio_trg` or `bio_targ` target-biomass variable or Equation 5:3.2.4 exists. Following root mass maintenance ([lines 71–80](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L71-L80)), [`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L82-L101) sequentially tops up reproductive yield (`seed`), foliage (`leaf`), and woody/herbaceous stem (`stem`) pools from daily remaining assimilates `mass_left` before summing above-ground biomass `ab_gr`:

```fortran
        mass_act = pl_mass(j)%seed(ipl)%m
        mass_opt = seed_mass_frac * pl_mass(j)%tot(ipl)%m
        if (mass_act < mass_opt) then
          mass_add = mass_opt - mass_act
          mass_add = Min (mass_add, mass_left)
          pl_mass(j)%seed(ipl)%m = pl_mass(j)%seed(ipl)%m + mass_add
          mass_left = mass_left - mass_add
        end if
        !! next maintain leaf component
        mass_act = pl_mass(j)%leaf(ipl)%m
        mass_opt = leaf_mass_frac * pl_mass(j)%tot(ipl)%m
        if (mass_act < mass_opt) then
          mass_add = mass_opt - mass_act
          mass_add = Min (mass_add, mass_left)
          pl_mass(j)%leaf(ipl)%m = pl_mass(j)%leaf(ipl)%m + mass_add
          mass_left = mass_left - mass_add
        end if
        !! remainder goes to stem
        pl_mass(j)%stem(ipl)%m = pl_mass(j)%stem(ipl)%m + mass_left
        pl_mass(j)%ab_gr(ipl)%m = pl_mass(j)%stem(ipl)%m + pl_mass(j)%leaf(ipl)%m + pl_mass(j)%seed(ipl)%m
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $bio_{\text{trg}}$ (kg/ha) | Not available | No SWAT+ input; `BIO_TARG` in SWAT 2009 (metric tons/ha) |
| $\Delta bio_i$ (kg/ha) | `bioday` | Potential increase in `pl_biomass_gro` |
| $\Delta bio_{\text{act}}$ (kg/ha) | `pl_mass_up%m` | Reduced by stress, not by a target |
| $bio_{i-1}$ (kg/ha) | `pl_mass(j)%tot(ipl)%m` | Plant biomass before the daily update |

### Changes from SWAT 2009

SWAT+ removes the per-operation `bio_trg` annual biomass override (`5:3.2.4`); daily actual biomass comes solely from stress-scaled RUE growth (`pl_biomass_gro`) partitioned across plant organs (`pl_partition`).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:3.2.1, Eq. 5:3.2.4 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
