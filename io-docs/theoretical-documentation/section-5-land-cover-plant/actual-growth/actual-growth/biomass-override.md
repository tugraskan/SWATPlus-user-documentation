# Biomass Override

In legacy SWAT 2009 documentation (Neitsch et al., 2011), an optional user-specified target biomass ($bio_{\text{trg}}$) could bypass annual stress and asymptote daily biomass increase toward the user target:

$$\Delta bio_{\text{act}} = \Delta bio_i \cdot \frac{bio_{\text{trg}} - bio_{i-1}}{bio_{\text{trg}}} \qquad \text{5:3.2.4}$$

where $\Delta bio_{\text{act}}$ is actual biomass increase on day $i$ ($\text{kg/ha}$), $\Delta bio_i$ is potential biomass increase on day $i$ ($\text{kg/ha}$), $bio_{\text{trg}}$ is user-specified target biomass ($\text{kg/ha}$), and $bio_{i-1}$ is total accumulated plant biomass on day $i - 1$ ($\text{kg/ha}$).

In SWAT+, the target biomass override and Equation 5:3.2.4 are **not implemented**: daily plant growth cannot be forced to a user-specified annual target via management schedules, although environmental stress can still be disabled using the basin no-stress option. Instead of target-biomass scaling, SWAT+ dispatches stress-scaled daily growth into roots, seeds/fruit, leaves, and stems by maintaining optimal organ mass fractions sequentially.

### Source Code Implementation

**Classification: Removed (`5:3.2.4` / `bio_trg` absent; replaced by organ-priority mass partitioning in `pl_partition`).**

Searching the entire SWAT+ source confirms no `bio_trg` or `bio_targ` target-biomass variable or Equation 5:3.2.4 exists. Following root mass maintenance (`lines 68–75`), [`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L82-L101) sequentially tops up reproductive yield (`seed`), foliage (`leaf`), and woody/herbaceous stem (`stem`) pools from daily remaining assimilates `mass_left` before summing above-ground biomass `ab_gr`:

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

Table 5:3-2: SWAT+ status of legacy biomass override inputs and stress bypass alternative.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $bio_{\text{trg}}/1000$ ($\text{t/ha}$) | `BIO_TARG` | Not implemented in SWAT+ |
| Basin stress-bypass option (`0`, `1`, `2`) | `bsn_cc%nostress` | [nostress](../../../../introduction-1/basin-1/codes.bsn/nostress.md) in `codes.bsn` |

### Related literature

The legacy asymptotic target-biomass override (Equation 5:3.2.4) was documented in Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ removes the per-operation `bio_trg` annual biomass override (`5:3.2.4`); daily actual biomass comes solely from stress-scaled RUE growth (`pl_biomass_gro`) partitioned across plant organs (`pl_partition`).
