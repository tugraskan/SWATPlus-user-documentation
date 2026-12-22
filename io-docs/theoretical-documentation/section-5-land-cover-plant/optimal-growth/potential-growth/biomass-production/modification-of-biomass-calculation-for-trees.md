# Modification of Biomass Calculation for Trees

Unlike annuals and herbaceous perennials that complete growth within one calendar year, forest and orchard stands require multiple years to mature from seedlings into full-stature trees. In SWAT+, database radiation-use efficiency represents a mature tree stand, while thermal heat units define the intra-annual growing window between budburst and seed maturation.

In the legacy SWAT 2009 formulation (Neitsch et al., 2011), annual biomass accumulation in immature tree stands was bounded daily by:

$$
bio_{\text{annual}} = 1000\,\left(\frac{yr_{\text{cur}}}{yr_{\text{fulldev}}}\right)\,bio_{\text{fulldev}} \qquad \text{5:2.1.9}
$$

where:

- $bio_{\text{annual}}$ is the maximum allowable annual biomass accumulation ($\text{kg/ha}$).
- $yr_{\text{cur}}$ is the stand age ($\text{years}$).
- $yr_{\text{fulldev}}$ is years to full development ($\text{years}$).
- $bio_{\text{fulldev}}$ is the maximum biomass of a mature stand ($\text{metric tons/ha}$).

In SWAT+, Equation 5:2.1.9 is **not applied daily**: immature tree growth is instead constrained through age-scaled maximum leaf area index during canopy development (see [Canopy Cover and Height](../canopy-cover-and-height.md)), and excess above-ground perennial biomass above the stand maximum threshold is transferred to residue at year-end.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.1.9 Annual tree biomass limit | $bio_{\text{annual}} = 1000\,\left(\frac{yr_{\text{cur}}}{yr_{\text{fulldev}}}\right)\,bio_{\text{fulldev}}$ | **Not implemented**: replaced by age-scaled leaf area in `pl_leaf_gro` and year-end die-off in `pl_mortality` |

In `pl_biomass_gro`, daily biomass accumulation no longer caps woody stands against Equation 5:2.1.9 (local variable `rto = 1.` is initialized and unused). Instead, on the final day of each year (`if (time%end_yr == 1)` in `pl_grow`), [`pl_mortality.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_mortality.f90#L24-L55) evaluates excess above-ground biomass relative to `pldb(idp)%bmx_peren * 1000.` ($\text{kg/ha}$) and partitions dead shoots and roots to surface and soil residue pools:

```fortran
      bm_dieoff = (1. + pldb(idp)%bm_dieoff) * (pl_mass(j)%ab_gr(ipl)%m - (pldb(idp)%bmx_peren * 1000.))  !t/ha -> kg/ha
      if (bm_dieoff > 1.e-6 .and. pl_mass(j)%ab_gr(ipl)%m > bm_dieoff) then

        !! partition all plant components by above ground ratio

        rto = bm_dieoff / pl_mass(j)%ab_gr(ipl)%m  ! Fraction of dead biomass

        rto = amin1 (1., rto)

        !! add dead material to residue
        rto1 = 1. - rto  ! Fraction remaining of living biomass
        rto1 = max (0., rto1)

        !! add above ground biomass that has died off to surface residue pools
        pl_mass(j)%abg_rsd(ipl) = pl_mass(j)%abg_rsd(ipl) + rto * pl_mass(j)%ab_gr(ipl)
        pl_mass(j)%abg_rsd_tot = pl_mass(j)%abg_rsd_tot + rto * pl_mass(j)%ab_gr(ipl)

        !! add dead roots to soil residue pools
        do ly = 1, soil(j)%nly
          soil1(j)%pl(ipl)%rsd(ly)%blg = soil1(j)%pl(ipl)%rsd(ly)%blg + rto * pcom(j)%plg(ipl)%rtfr(ly) &
                                                                          * pl_mass(j)%root(ipl)
        end do

        ! Reduce remaining living biomass
        pl_mass(j)%tot(ipl) = rto1 * pl_mass(j)%tot(ipl)
        pl_mass(j)%ab_gr(ipl) = rto1 * pl_mass(j)%ab_gr(ipl)
        pl_mass(j)%leaf(ipl) = rto1 * pl_mass(j)%leaf(ipl)
        pl_mass(j)%stem(ipl) = rto1 * pl_mass(j)%stem(ipl)
        pl_mass(j)%seed(ipl) = rto1 * pl_mass(j)%seed(ipl)
        pl_mass(j)%root(ipl) = rto1 * pl_mass(j)%root(ipl)

      end if
```

By source reading:

- Line 24 multiplies excess biomass (`ab_gr%m - bmx_peren * 1000.`) by `(1. + pldb(idp)%bm_dieoff)`. When `bm_dieoff` uses its default `1.00` (set when `bm_dieoff <= 1.e-6` in `plantparm_init`), any qualifying excess is doubled before computing the die-off fraction `rto`, reducing above-ground biomass below `bmx_peren * 1000.`.
- `pl_mortality` executes on all plant types when `time%end_yr == 1` (`bmx_peren == 0.` avoids triggering when `bm_dieoff > 0.` because `2 * ab_gr%m > ab_gr%m`).

Other inputs and state used here: perennial biomass die-off factor, held in `pldb(idp)%bm_dieoff` ([bm\_dieoff](../../../../../introduction-1/databases/plants.plt/bm_dieoff.md) in `plants.plt` (defaults to `1.00`)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $yr_{\text{fulldev}}$ (years) | `pldb(idp)%mat_yrs` | [yrs\_mat](../../../../../introduction-1/databases/plants.plt/yrs_mat.md) in `plants.plt` |
| $bio_{\text{fulldev}}$ (metric tons/ha) | `pldb(idp)%bmx_peren` | [bm\_tree\_max](../../../../../introduction-1/databases/plants.plt/bm_tree_max.md) in `plants.plt` |
| $yr_{\text{cur}}$ (years) | `pcom(j)%plcur(ipl)%curyr_mat` | Stand age; limits `laimax` in `pl_leaf_gro` |
| $bio_{\text{annual}}$ (kg/ha) | Not computed | No annual biomass limit exists in SWAT+ |

### Changes from SWAT 2009

SWAT+ removes the daily Equation 5:2.1.9 cap from `pl_biomass_gro`, instead limiting sapling leaf area index by age in `pl_leaf_gro` and transferring excess above-ground biomass (`ab_gr%m > bmx_peren * 1000.`) plus proportional roots to residue at year-end inside `pl_mortality`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.1.1.2, Eq. 5:2.1.9 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
