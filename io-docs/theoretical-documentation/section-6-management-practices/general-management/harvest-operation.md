# Harvest Operation

The harvest operation removes plant biomass or surface residue as yield without explicitly ending the plant's life cycle. It is most commonly used to cut hay or grass, collect grain from standing crops, lift tubers, or bale stover left on the soil surface. Carbon, nitrogen, and phosphorus move with the harvested mass from each plant or residue pool.

### Standing Forage and Regrowth

For standing-forage harvest (including biomass, tree, and stripper harvest types), the operation harvest index and collection efficiency combine to determine potential yield from standing seed, leaf, and stem mass:

$$
Y_{\text{pot}} = h\,e\,A
$$

where:

* $Y_{\text{pot}}$ is the potential harvested biomass yield (kg/ha),
* $h$ is the harvest index specified for the cutting operation (dimensionless),
* $e$ is the harvest collection efficiency (dimensionless), and
* $A$ is the standing aboveground seed, leaf, and stem mass before harvest (kg/ha).

A forage cut proceeds only when total plant biomass exceeds the operation's minimum biomass threshold and the aboveground biomass remaining after subtracting potential yield also exceeds that minimum. Pest stress then reduces the harvested yield:

$$
Y_{\text{for}} = (1 - s)\,Y_{\text{pot}}
$$

where:

* $Y_{\text{for}}$ is the forage yield after pest stress (kg/ha),
* $s$ is the pest-stress fraction (dimensionless), and
* $Y_{\text{pot}}$ is the potential harvested biomass yield (kg/ha).

After forage is removed, the plant's leaf area index and accumulated fraction of potential heat units are set back to shift development toward an earlier, faster-growing stage:

$$
L' = (1 - 0.5\,h\,e)\,L
$$

where:

* $L'$ is the post-cut leaf area index ($\text{m}^{2}\text{/m}^{2}$),
* $L$ is the pre-cut leaf area index ($\text{m}^{2}\text{/m}^{2}$),
* $h$ is the harvest index specified for the cutting operation (dimensionless), and
* $e$ is the harvest collection efficiency (dimensionless).

The same factor $(1 - 0.5\,h\,e)$ sets back the plant's accumulated heat-unit fraction when remaining total plant biomass exceeds $0.001\ \text{kg/ha}$.

### Grain, Tubers, and Stover

For grain (and picker) harvests, yield is drawn from the seed pool; for tuber (and peanut) harvests, yield is drawn from the root pool. In both cases, harvest efficiency and pest stress determine exported yield:

$$
Y_{\text{gt}} = (1 - s)\,e\,B
$$

where:

* $Y_{\text{gt}}$ is the harvested grain or tuber yield (kg/ha),
* $s$ is the pest-stress fraction (dimensionless),
* $e$ is the harvest collection efficiency (dimensionless), and
* $B$ is the preharvest seed mass for grain or root mass for tubers (kg/ha).

Uncollected grain is transferred to the top soil layer's active humus pool. Uncollected root mass from tuber harvest is distributed among soil layers according to root depth fractions, aboveground biomass is moved to surface residue, and all live plant mass pools are zeroed.

For stover (surface residue) removal, SWAT+ removes residue from the targeted plant's surface residue pool while maintaining a minimum retained residue threshold:

$$
S = \min\!\left(h\,e_{\text{rsd}}\,R,\;\max(0,\,R - R_{\min})\right)
$$

where:

* $S$ is the stover mass removed (kg/ha),
* $h$ is the harvest index for residue removal (dimensionless),
* $e_{\text{rsd}}$ is the effective collection efficiency (dimensionless),
* $R$ is the targeted plant's surface residue mass before removal (kg/ha), and
* $R_{\min}$ is the minimum residue mass to retain on the surface (kg/ha).

Residue removal applies when the targeted plant's surface residue exceeds $10^{-6}\ \text{kg/ha}$.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Standing-forage potential and pest-adjusted yield | Unnumbered | Direct in [`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L41-L52); component/total mass accounting diverges under pest stress and clippings use already-scaled `pl_yield`. |
| Post-cut leaf area and heat-unit setback | Unnumbered | Modified from SWAT 2009: uses `1. - 0.5 * hi_tot` when `tot%m > 0.001` in [`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L124-L133). |
| Grain and tuber yield | Unnumbered | Direct in [`mgt_harvgrain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L45-L60) and [`mgt_harvtuber.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L45-L61); `mgt_harvgrain` pesticide export divides by post-removal mass, and `mgt_harvtuber` leaves `gro = "y"` and sends the `seed` (tuber) pool to surface residue with `ab_gr`. |
| Stover removal and retention floor | Unnumbered | Direct in [`mgt_harvresidue.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L62-L79), with efficiency override from `op3` / `const` when `>= 1.e-5`. |

#### Dispatch and scheduling

Scheduled `harv` operations in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L154-L240) and decision-table `harvest` actions in [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L517-L578) read harvest parameters from [harv.ops](../../../introduction-1/management-practices/harv.ops/README.md) ([harv_typ](../../../introduction-1/management-practices/harv.ops/harv_typ.md)) and dispatch `biomass`, `tree`, and `stripper` to `mgt_harvbiomass`; `grain` and `picker` to `mgt_harvgrain`; `tuber` and `peanuts` to `mgt_harvtuber`; and `residue` to `mgt_harvresidue`. Scheduled `residue` harvest can also run on a non-growing plant ([`#L221-L232`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L221-L232)), whereas decision-table `harvest` gates all types on `biomass > bm_min` ([`#L540`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L540)).

Both callers exhibit bookkeeping defects logged in [Model issues](../../../../MODEL_ISSUES.md): `mgt_sched` adds the shared `pl_yield` even after a failed `bm_min` check or a `residue` call ([`#L164-L196`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L164-L196), and [`mgt_harvbiomass.f90#L46`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L46) leaves `pl_yield` set when [`#L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L49) fails); `actions` `harvest` doubles `harv_num_yr` (`#L566-L567`), adds uninitialized local `yield` (`0.`) to `bsn_crop_yld` (`#L572`), and matches soft-calibration names against `mgt%op_char` rather than the action option (`#L578`).

#### Biomass, grain, tuber, and residue excerpts

[`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L41-L52)

```fortran
      !! remove yield from seed, leaf, and stem - using hi_ovr for all parts
      hi_tot = hi_ovr * harveff
      harv_seed = hi_tot * pl_mass(j)%seed(ipl)
      harv_leaf = hi_tot * pl_mass(j)%leaf(ipl)
      harv_stem = hi_tot * pl_mass(j)%stem(ipl)
      pl_yield = harv_seed + harv_leaf + harv_stem

      !! check if above ground > minimum biomass to cut
      if (pl_mass(j)%ab_gr(ipl)%m - pl_yield%m > harvop_db(iharvop)%bm_min) then

      !! apply pest stress to harvest index - mass lost due to pests - don't add to residue
      pl_yield = (1. - pcom(j)%plcur(ipl)%pest_stress) * pl_yield
```

In [`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L104-L114), component pools subtract the pre-stress amounts (`harv_seed`, `harv_leaf`, `harv_stem`), whereas `tot` and `ab_gr` subtract pest-stressed `pl_yield`, and surface clippings add `(1. - harveff) * pl_yield` even though `pl_yield` is already multiplied by `harveff`. These accounting discrepancies are tracked in [Model issues](../../../../MODEL_ISSUES.md).

[`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L104-L114)

```fortran
      !! update remaining plant organic pools
      pl_mass(j)%seed(ipl) = pl_mass(j)%seed(ipl) - harv_seed
      pl_mass(j)%leaf(ipl) = pl_mass(j)%leaf(ipl) - harv_leaf
      pl_mass(j)%stem(ipl) = pl_mass(j)%stem(ipl) - harv_stem
      pl_mass(j)%tot(ipl) = pl_mass(j)%tot(ipl) - pl_yield
      pl_mass(j)%ab_gr(ipl) = pl_mass(j)%ab_gr(ipl) - pl_yield

      !! add clippings (biomass left behind) to surface residue pool
      clip = 1. - harveff
      harv_left = clip * pl_yield
      pl_mass(j)%abg_rsd(ipl) = harv_left + pl_mass(j)%abg_rsd(ipl)
```

[`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L124-L133)

```fortran
      if (pl_mass(j)%tot(ipl)%m > 0.001) then
        !! assume the lai biomass relationship - 0.5 lai decline for biomass removal
        pcom(j)%plg(ipl)%lai = pcom(j)%plg(ipl)%lai * (1. - 0.5 * hi_tot)
        pcom(j)%plcur(ipl)%phuacc = pcom(j)%plcur(ipl)%phuacc * (1. - 0.5 * hi_tot)
        pcom(j)%plg(ipl)%root_frac = pl_mass(j)%root(ipl)%m / pl_mass(j)%tot(ipl)%m
      else
        pl_mass(j)%tot(ipl)%m = 0.
        pcom(j)%plg(ipl)%lai = 0.
        pcom(j)%plcur(ipl)%phuacc = 0.
      end if
```

[`mgt_harvgrain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L45-L60) routes uncollected seed into `soil1(j)%hact(1)` (the active humus pool, although the source comment calls it slow humus). At [`#L63-L70`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L63-L70), the pesticide export fraction divides `pl_yield%m` by post-removal `pl_mass(j)%tot(ipl)%m`, which can overstate export and clamp `yld_rto` at `1.`.

[`mgt_harvgrain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L45-L60)

```fortran
      !! remove seed mass from total plant mass and calculate yield
      pl_mass(j)%tot(ipl) = pl_mass(j)%tot(ipl) - pl_mass(j)%seed(ipl)
      pl_mass(j)%ab_gr(ipl) = pl_mass(j)%ab_gr(ipl) - pl_mass(j)%seed(ipl)
      pl_yield = harveff * pl_mass(j)%seed(ipl)

      !! apply pest stress to harvest index - mass lost due to pests - don't add to residue
      pl_yield = (1. - pcom(j)%plcur(ipl)%pest_stress) * pl_yield
      !! add plant carbon for printing
      hpc_d(j)%harv_abgr_c = hpc_d(j)%harv_abgr_c + pl_yield%c

      !! add seed mass from harv efficiency to slow humus pool of soil - to preserve balances
      harveff1 = 1. - harveff
      soil1(j)%hact(1) = harveff1 * pl_mass(j)%seed(ipl) + soil1(j)%hact(1)

      !! zero seed mass
      pl_mass(j)%seed(ipl) = plt_mass_z
```

[`mgt_harvtuber.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L45-L61) subtracts pre-stress `pl_yield` from `root` before applying pest stress, then distributes remaining roots across soil layers and transfers `ab_gr` to `abg_rsd` while zeroing all live pools at [`#L98-L107`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L98-L107) without clearing `gro`. The yield comes from the root pool, while the tuber built during growth is held in the `seed` pool; [`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L101) counts that pool in `ab_gr`, so it goes to surface residue instead of the yield.

[`mgt_harvtuber.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L45-L61)

```fortran
      !! multiply root biomass by harvest efficiency
      pl_yield = harveff * pl_mass(j)%root(ipl)

      !! remove harvested root mass from existing root mass
      pl_mass(j)%root(ipl) = pl_mass(j)%root(ipl) - pl_yield

      !! update root fractions in each layer
      call pl_rootfr(j)

      !! allocate remaining dead roots, N, P to soil layers
      do ly = 1, soil(j)%nly
        soil1(j)%pl(ipl)%rsd(ly)%blg = soil1(j)%pl(ipl)%rsd(ly)%blg + pcom(j)%plg(ipl)%rtfr(ly) *  &
                                                                      pl_mass(j)%root(ipl)
      end do

      !! apply pest stress to harvest index - mass lost due to pests - don't add to residue
      pl_yield = (1. - pcom(j)%plcur(ipl)%pest_stress) * pl_yield
```

[`mgt_harvresidue.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L46-L53) substitutes `harvop_db(iharvop)%eff` whenever the passed override `harveff < .00001`. Note that pesticide partitioning in `mgt_harvbiomass` (`#L58-L102`) and `mgt_harvtuber` (`#L64-L95`) accounts for `harvest_sink` separately from dry mass.

[`mgt_harvresidue.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L62-L79)

```fortran
      if (pl_mass(j)%abg_rsd(ipl)%m > 1.e-6) then

        rsd_removed = net_eff * pl_mass(j)%abg_rsd(ipl)

        ! Check to see if more residue was removed than allowed
        if ((pl_mass(j)%abg_rsd(ipl)%m - rsd_removed%m) < bm_min) then
            !! floor at zero: residue already below bm_min gives a negative fraction,
            !! which would ADD mass rather than remove it and pin the pool at bm_min
            reduction_frac = max (0., (pl_mass(j)%abg_rsd(ipl)%m - bm_min) /            &
                                       pl_mass(j)%abg_rsd(ipl)%m)
            rsd_removed = reduction_frac * pl_mass(j)%abg_rsd(ipl)
        endif

        pl_mass(j)%abg_rsd(ipl) = pl_mass(j)%abg_rsd(ipl) - rsd_removed
        pl_mass(j)%abg_rsd_tot = pl_mass(j)%abg_rsd_tot - rsd_removed
        if (pl_mass(j)%abg_rsd_tot%m < 1.e-6) then
          pl_mass(j)%abg_rsd_tot = orgz
        endif
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $Y_{\text{pot}}$, $Y_{\text{for}}$ | `pl_yield%m` (before and after pest stress) | Computed in [`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L46-L52) |
| $Y_{\text{gt}}$ | `pl_yield%m` | Computed in [`mgt_harvgrain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L48-L51) or [`mgt_harvtuber.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L46-L61) |
| $S$ | `rsd_removed%m` | Computed in [`mgt_harvresidue.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L64-L73) |
| $h$ | `harvop_db(iharvop)%hi_ovr` | [harv_idx](../../../introduction-1/management-practices/harv.ops/harv_idx.md) in `harv.ops` |
| $e$ | `harvop_db(iharvop)%eff` | [harv_eff](../../../introduction-1/management-practices/harv.ops/harv_eff.md) in `harv.ops` |
| $e_{\text{rsd}}$ | `eff` (`harveff` if `>= 1.e-5`, else `harvop_db(iharvop)%eff`) | [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) or [harv_eff](../../../introduction-1/management-practices/harv.ops/harv_eff.md) |
| $A$ | `seed + leaf + stem` dry mass | Standing aboveground plant pools (`pl_mass(j)`) |
| $B$ | `pl_mass(j)%seed(ipl)%m` or `pl_mass(j)%root(ipl)%m` | Preharvest seed (grain) or root (tuber) pool |
| $R$ | `pl_mass(j)%abg_rsd(ipl)%m` | Targeted plant surface residue pool |
| $R_{\min}$ | `harvop_db(iharvop)%bm_min` | [harv_bm_min](../../../introduction-1/management-practices/harv.ops/harv_bm_min.md) in `harv.ops` |
| $s$ | `pcom(j)%plcur(ipl)%pest_stress` | Plant pest-stress fraction |
| $L$, $L'$ | `pcom(j)%plg(ipl)%lai` (before and after setback) | Plant leaf area index |

### Changes from SWAT 2009

* Splits the single legacy harvest-only cutting operation into type-specific routines for standing forage, grain, tubers, and surface residue.
* Removes the fallback to the plant database harvest index and the zero-efficiency full-collection convention; biomass, grain, and tuber routines read the harvest operation fields directly (only residue harvest falls back to the operation efficiency when the schedule override is below $10^{-5}$).
* Applies a half-rate regrowth setback $(1 - 0.5\,h\,e)$ to leaf area index and accumulated heat units in forage cuts instead of the full removed fraction.

Table 6:1-2: SWAT 2009 harvest variables mapped to SWAT+ equivalents (replaces legacy Table 6:1-2 image).

| SWAT 2009 variable (`.mgt`) | SWAT+ field | Origin |
| --- | --- | --- |
| `MONTH/DAY` or `HUSC` | `mon`/`day` or `hu_sch` | `management.sch` (`mgt_operatn`) |
| `MGT_OP = 7` | `op_typ = harv` (or `harvest` action) | `management.sch` or `lum.dtl` |
| `HI_OVR` | `harvop_db%hi_ovr` | [harv_idx](../../../introduction-1/management-practices/harv.ops/harv_idx.md) in `harv.ops` |
| `HARVEFF` | `harvop_db%eff` (and `op_data3` for residue) | [harv_eff](../../../introduction-1/management-practices/harv.ops/harv_eff.md) in `harv.ops` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.2, Table 6:1-2, pp. 357–358. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=384)
