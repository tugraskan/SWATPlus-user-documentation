# Harvest Operation

The harvest operation removes plant biomass or surface residue as yield without a separate step to kill the plant. It is most often used to cut hay or grass. It can also collect grain, lift tubers, or bale the stover left on the soil surface. The carbon, nitrogen, and phosphorus in the harvested material leave the field with it.

The harvest type determines which material is taken:

* **Cutting harvests** (biomass, tree, and stripper) take a share of the standing seed, leaves, and stems.
* **Grain and picker harvests** take the seed. **Tuber and peanut harvests** take the roots, and the aboveground plant becomes surface residue. [Harvest Efficiency](../../section-5-land-cover-plant/actual-growth/actual-yield/harvest-efficiency.md) gives the yield and the amount left behind.
* **Residue harvests** take surface residue.

### Cutting and Regrowth

The yield of a cutting harvest is a fraction of the standing aboveground biomass, reduced by any loss to pests:

$$
Y = (1 - s)\,h\,e\,A
$$

where:

* $Y$ is the harvested yield (kg/ha),
* $s$ is the fraction of the yield lost to pests (dimensionless),
* $h$ is the harvest index specified for the operation (dimensionless),
* $e$ is the harvest efficiency (dimensionless), and
* $A$ is the aboveground biomass before harvest (kg/ha).

The cut is made only if the aboveground biomass left standing would stay above the minimum set for the operation.

Cutting reduces the leaf area index and the accumulated heat units. Fewer accumulated heat units move the plant back to an earlier stage, when growth is usually faster. Both are reduced by half the fraction of biomass removed. For leaf area:

$$
L' = (1 - 0.5\,h\,e)\,L
$$

where:

* $L'$ is the leaf area index after the cut ($\text{m}^{2}\text{/m}^{2}$),
* $L$ is the leaf area index before the cut ($\text{m}^{2}\text{/m}^{2}$),
* $h$ is the harvest index specified for the operation (dimensionless), and
* $e$ is the harvest efficiency (dimensionless).

The accumulated heat unit fraction is multiplied by the same factor.

### Residue Removal

Residue removal is limited so that a minimum cover stays on the surface:

$$
S = \min\!\left(h\,e\,R,\; R - R_{\min}\right), \qquad R > R_{\min}
$$

where:

* $S$ is the residue removed (kg/ha),
* $h$ is the harvest index specified for the operation (dimensionless),
* $e$ is the harvest efficiency (dimensionless),
* $R$ is the surface residue of the harvested plant (kg/ha), and
* $R_{\min}$ is the residue that must remain (kg/ha).

No residue is removed when it is already at or below the minimum.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Yield of a cutting harvest | Unnumbered | Direct in [`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L41-L52); see known implementation issues below |
| Leaf area and heat units after a cut | Unnumbered | Direct in [`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L124-L133) |
| Residue removal | Unnumbered | Direct in [`mgt_harvresidue.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L62-L73) |

**Starting a harvest.** A `harv` operation in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) or a `harvest` action in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md) names a plant, or `all`, and a record in [harv.ops](../../../introduction-1/management-practices/harv.ops/README.md). The record's [harv_typ](../../../introduction-1/management-practices/harv.ops/harv_typ.md) [selects the harvest routine](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L163-L185). The plant's total biomass must first exceed [harv_bm_min](../../../introduction-1/management-practices/harv.ops/harv_bm_min.md). A scheduled residue harvest of a plant that is no longer growing [skips this test](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L221-L232).

**Cutting harvests.** The yield is found first, then the standing biomass is checked, and then the pest loss is applied. [`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L41-L52):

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

The pest loss is zero unless plant calibration [sets it](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_read_parms_cal.f90#L98-L99). Leaf area and heat units are then reduced. [`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L124-L133):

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

**Residue harvests.** The efficiency can be given with the operation, in [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) or [const](../../../introduction-1/decision-tables/lum.dtl/const.md). If it is zero, the `harv.ops` value [is used](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L45-L53). [`mgt_harvresidue.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L62-L73):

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
```

Residue removed is not counted as crop yield. Only its carbon is [reported](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L81).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $Y$ | `pl_yield%m` | Calculated |
| $s$ | `pcom(j)%plcur(ipl)%pest_stress` | Plant calibration; zero otherwise |
| $h$ | `harvop_db(iharvop)%hi_ovr` | [harv_idx](../../../introduction-1/management-practices/harv.ops/harv_idx.md) |
| $e$ | `harvop_db(iharvop)%eff`, or `eff` for residue | [harv_eff](../../../introduction-1/management-practices/harv.ops/harv_eff.md), or the value given with a residue harvest |
| $A$ | Sum of `pl_mass(j)%seed(ipl)`, `%leaf(ipl)`, and `%stem(ipl)` | Current plant biomass |
| $L$, $L'$ | `pcom(j)%plg(ipl)%lai` | Before and after the cut |
| $S$ | `rsd_removed%m` | Calculated |
| $R$ | `pl_mass(j)%abg_rsd(ipl)%m` | Current surface residue |
| $R_{\min}$ | `harvop_db(iharvop)%bm_min` | [harv_bm_min](../../../introduction-1/management-practices/harv.ops/harv_bm_min.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (9)</summary>

* **Uncollected cuttings counted twice:** The yield already includes the efficiency, yet a share of it equal to one minus the efficiency is [also added to surface residue](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L108-L114). With an efficiency of zero, as in the supplied `grass_mulch` record, nothing is cut and no clippings are left (from source reading).
* **Pest loss in cutting harvests:** Seed, leaf, and stem lose the yield [before the pest loss](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L105-L107), but the plant totals lose it [after](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L108-L109), so the parts no longer add up to the totals (from source reading).
* **Yield recorded without a cut:** When the standing biomass check fails, nothing is removed, but the [yield already calculated](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L46-L49) is still [added to the crop yield totals](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L187-L196) (from source reading).
* **Yield totals from decision tables:** The `harvest` action [counts each harvest twice](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L564-L572) for the year but never in the simulation count, so the average annual yield is [not divided](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_output.f90#L311-L313) by the number of harvests. It also adds zero to the basin crop yield (from source reading).
* **Stover from decision tables:** The `harvest` action compares the minimum with [living plant biomass](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L536-L549), also for residue. After the plant is killed, no stover can be removed this way (from source reading).
* **Uncollected grain with the carbon model:** Grain left behind goes to the [active humus pool](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L55-L57), which the five-pool carbon model does not decompose (from source reading).
* **Pesticide in grain:** The share of plant pesticide leaving with the grain is the yield divided by the plant mass [after the grain is removed](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L46-L67), which overstates it (from source reading).
* **Tuber yield:** The yield comes from the [roots](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L45-L46), while the tuber formed during growth is held in the seed pool and [goes to surface residue](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L97-L99) (from source reading).
* **Plant after a tuber harvest:** All plant mass is [set to zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L101-L107), but the plant is still marked as growing and keeps its leaf area and heat units (from source reading).

</details>

### Changes from SWAT 2009

* Grain, tuber, and residue harvests have their own calculations. SWAT 2009 had one harvest calculation based on a fraction of plant biomass.
* The harvest index for cutting comes only from the harvest operation. SWAT 2009 used the plant's own index when none was given.
* An efficiency of zero removes nothing. SWAT 2009 treated it as full removal.
* Leaf area and heat units are reduced by half the fraction of biomass removed. SWAT 2009 reduced them by the full fraction.

The harvest inputs of SWAT 2009 (Table 6:1-2) correspond to these SWAT+ inputs:

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| MONTH/DAY or HUSC | [mon](../../../introduction-1/landuse-and-management/management.sch/mon.md) and [day](../../../introduction-1/landuse-and-management/management.sch/day.md), or [hu_sch](../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) |
| MGT_OP = 7 | [op_typ](../../../introduction-1/landuse-and-management/management.sch/op_typ.md) `harv`, or decision-table action `harvest` |
| HI_OVR | [harv_idx](../../../introduction-1/management-practices/harv.ops/harv_idx.md) |
| HARVEFF | [harv_eff](../../../introduction-1/management-practices/harv.ops/harv_eff.md) |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:1.2, Table 6:1-2, pp. 357–358. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=384)
