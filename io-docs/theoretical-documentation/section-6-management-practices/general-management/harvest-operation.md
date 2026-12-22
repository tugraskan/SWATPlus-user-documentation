# Harvest Operation

Harvest exports crop material as yield. Cutting forage removes part of the standing leaves, stems, and seed while leaving the crop available to regrow. Grain harvest removes the accumulated seed pool, tuber harvest uses the root pool and clears the standing plant mass, and stover harvest removes material already in surface residue. Carbon, nitrogen, and phosphorus move with the material in each pool.

### Standing forage and regrowth

The harvest index specified for the cut and the collection efficiency together determine the potential yield from standing forage.

$$
Y_{\text{pot}} = h\,e\,A \qquad \text{6:1.2.1}
$$

where:

- $Y_{\text{pot}}$ is the potential yield (kg/ha).
- $h$ is the harvest index of the operation (dimensionless).
- $e$ is the collection efficiency (dimensionless).
- $A$ is the standing seed, leaf, and stem mass before harvest (kg/ha).

A cut proceeds only if the plant's total biomass exceeds the minimum and the aboveground biomass left after subtracting potential yield also exceeds that minimum.

Pests reduce the amount collected:

$$
Y = (1-s)Y_{\text{pot}} \qquad \text{6:1.2.2}
$$

where:

- $Y$ is the harvested yield (kg/ha).
- $s$ is the pest-stress fraction (dimensionless).
- $Y_{\text{pot}}$ is the potential yield (kg/ha).

For standing forage the model credits clippings equal to the uncollected fraction of this already efficiency-scaled yield. Consequently, the credited clippings and reported yield need not agree with the loss from the standing pools.

Cutting also sets back the canopy:

$$
L' = (1-0.5\,h\,e)L \qquad \text{6:1.2.3}
$$

where:

- $L'$ is the leaf area index after the cut ($\text{m}^2/\text{m}^2$).
- $h$ is the harvest index of the operation (dimensionless).
- $e$ is the collection efficiency (dimensionless).
- $L$ is the leaf area index before the cut ($\text{m}^2/\text{m}^2$).

The same multiplier sets back the accumulated fraction of potential heat units.

### Grain, tubers, and stover

Grain and tuber yields are a share of a single pool:

$$
Y = (1-s)e\,B \qquad \text{6:1.2.4}
$$

where:

- $Y$ is the harvested yield (kg/ha).
- $s$ is the pest-stress fraction (dimensionless).
- $e$ is the collection efficiency (dimensionless).
- $B$ is the seed pool for grain, or the root pool for tubers, before harvest (kg/ha).

The uncollected grain goes to a top-layer soil organic pool. Uncollected root material from tuber harvest is distributed among soil layers, and the aboveground material goes to surface residue.

Stover harvest removes surface residue but leaves a minimum amount in the field:

$$
S = \min\!\left(h\,e\,R,\ \max(0,R-R_{\min})\right) \qquad \text{6:1.2.5}
$$

where:

- $S$ is stover removed (kg/ha).
- $h$ is the harvest index of the operation (dimensionless).
- $e$ is the collection efficiency (dimensionless).
- $R$ is the surface residue of the crop before removal (kg/ha).
- $R_{\min}$ is the minimum residue to retain (kg/ha).

The calculation applies to a positive residue pool above the model's small-mass cutoff and to nonnegative input fractions.

![Diagram of the operation](../../../.gitbook/assets/gm2.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:1.2.1 Potential forage yield | $Y_{\text{pot}} = h\,e\,A$ | **Modified**. [mgt_harvbiomass.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L37-L52) uses the operation index times efficiency on each aboveground component. `tree` and `stripper` also use this routine for harvest-only. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L166-L183), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L542-L560) |
| 6:1.2.2 Forage yield after pest stress | $Y = (1-s)Y_{\text{pot}}$ | **Modified**. `mgt_harvbiomass` scales the exported amount by `1. - pest_stress`, but removes the unscaled amounts from the component pools. |
| 6:1.2.3 Leaf area setback | $L' = (1-0.5\,h\,e)L$ | **Modified**. [mgt_harvbiomass.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L104-L133) uses `(1 - harveff) * pl_yield` for clippings and the half-rate setback for both leaf area and heat units. It updates the root fraction when total biomass exceeds 0.001 kg/ha. Otherwise it zeroes total dry mass, leaf area, and accumulated heat-unit fraction. |
| 6:1.2.4 Grain and tuber yield | $Y = (1-s)e\,B$ | **Modified**. [mgt_harvgrain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L39-L60) subtracts the entire seed pool from standing mass, credits the uncollected seed to the top-layer humus record `hact(1)`, and clears seed. The harvest-index floor changes the stored index. The current operation still takes yield from the existing seed pool. `picker` uses the same branch. |
| 6:1.2.5 Stover removal | $S = \min\!\left(h\,e\,R,\ \max(0,R-R_{\min})\right)$ | **Direct**. [mgt_harvresidue.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L39-L81) takes the efficiency override when it is at least 0.00001 and otherwise uses the database efficiency. It removes residue only above 0.000001 kg/ha and floors removal at zero if the pool is already below the minimum. It updates the crop and community surface pools and sets the stover carbon diagnostic for that call. |
| Tuber yield and plant mass | Not an equation | **Modified**. [mgt_harvtuber.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L40-L61) takes the efficient fraction of the root pool for potential yield, reduces reported yield for pest stress, and distributes the uncollected root pool by layer. [mgt_harvtuber.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L97-L107) transfers aboveground mass to surface residue and zeros all live mass pools. `peanuts` uses the same routine. The routine leaves growth, dormancy, and heat-unit state as they were, a suspected omission for this terminal mass transfer. For tuber plants whose seed pool is partitioned outside aboveground and root mass, clearing seed without routing it is a suspected loss of that pool. [pl_partition.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L51-L59), [pl_partition.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L81-L101) |
| Harvest index fallback and zero-efficiency override from SWAT 2009 | Not an equation | **Not implemented**. [mgt_read_harvops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_harvops.f90#L36-L46) reads whole records. The index and efficiency default to zero in [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L110-L117) and the biomass, grain, and tuber routines use their applicable record fields directly. Residue alone has the action-level efficiency fallback described below. |
| Minimum biomass and conditional dispatch | Not an equation | **Code-only safeguard**. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L158-L185) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L535-L561) require total live dry mass above the operation minimum in their main harvest branches. [mgt_harvbiomass.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L41-L49) adds the remaining-aboveground check. |
| Yield bookkeeping | Not an equation | **Modified**. Suspected bugs. In [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L163-L196) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L539-L572), yield and harvest counters can be credited after a skipped harvest or a residue call, reusing `pl_yield` from a previous operation. The residue routine uses its own local removed mass. A failed remaining-biomass check also leaves potential yield assigned. The automatic harvest increments the annual count twice and adds local `yield`, initialized to zero, to basin yield. [mgt_harvresidue.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L58-L85), [mgt_harvbiomass.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L41-L49), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L88-L90), [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L846-L848) |
| Pesticide in harvested tissue | Not an equation | **Modified**. [mgt_harvbiomass.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L57-L102) splits pesticide among export, retained plant pools, and clippings. [mgt_harvtuber.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L63-L95) routes the remaining foliar pool to the surface and handles remaining internal pesticide according to `harvest_sink`. [mgt_harvgrain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L45-L48) removes seed before [mgt_harvgrain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L62-L80) computes the pesticide yield fraction using the post-removal denominator. A small remaining plant mass can therefore overstate the fraction capped at one or trigger zero export at the cutoff, a suspected bug. |
| Trace amount rounding | Not an equation | **Code-only safeguard**. Organic mass multiplication applies the same coefficient to dry mass, C, N, and P and zeros any input component with magnitude below $10^{-30}$. [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L488-L496), [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L387-L394) |

#### Scheduling and operation inputs

In [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md), [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L71) runs the current operation on a matching month and day or when a positive threshold is strictly exceeded. The heat-unit comparison uses the selected plant's accumulated fraction while it is growing and the HRU base fraction otherwise. The plant slot defaults to the first when no slot is resolved. For [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md), [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190) evaluates conditions, and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L99-L109) runs an action when a satisfied alternative enables it. Scheduled grain, tuber, and biomass harvests use the growing-plant branch. Scheduled residue collection can also run for a matching non-growing crop via [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L221-L232). The decision-table harvest applies its biomass threshold to all types, including residue, and has no separate non-growing residue branch. Both routes dispatch on harvest type in [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L154-L185) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L517-L561).

Inputs and state used on this page:

- Scheduled harvest timing: `op_typ` (`harv`), `mon`, `day`, `hu_sch`. Input: [`op_typ`](../../../introduction-1/landuse-and-management/management.sch/op_typ.md), [`mon`](../../../introduction-1/landuse-and-management/management.sch/mon.md), [`day`](../../../introduction-1/landuse-and-management/management.sch/day.md), [`hu_sch`](../../../introduction-1/landuse-and-management/management.sch/hu_sch.md)
- Scheduled harvest target and record: `op_data1` (plant/`all`), `op_data2` (harvest record), `op_data3` (residue efficiency override). Input: [`op_data1`](../../../introduction-1/landuse-and-management/management.sch/op_data1.md), [`op_data2`](../../../introduction-1/landuse-and-management/management.sch/op_data2.md), [`op_data3`](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) via [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L70-L76)
- Decision-table harvest action: `act_typ` (`harvest`), `option`, `fp`, `const`, `const2`. Input: [`act_typ`](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [`option`](../../../introduction-1/decision-tables/lum.dtl/option.md), [`fp`](../../../introduction-1/decision-tables/lum.dtl/fp.md), [`const`](../../../introduction-1/decision-tables/lum.dtl/const.md), [`const2`](../../../introduction-1/decision-tables/lum.dtl/const2.md) via [dtbl_lum_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L114-L120)
- Harvest operation parameters: `harv_typ`, `hi_ovr`, `eff`, `bm_min`. Input: [name_harvops](../../../introduction-1/management-practices/harv.ops/name_harvops.md), [`harv_typ`](../../../introduction-1/management-practices/harv.ops/harv_typ.md), [`harv_idx`](../../../introduction-1/management-practices/harv.ops/harv_idx.md), [`harv_eff`](../../../introduction-1/management-practices/harv.ops/harv_eff.md), [`harv_bm_min`](../../../introduction-1/management-practices/harv.ops/harv_bm_min.md)
- Plant seed growth and nutrient fractions: Harvest index and `cnyld` (seed P currently also uses `cnyld`). Input: [`plants.plt`](../../../introduction-1/databases/plants.plt/README.md), [`harv_idx_ws`](../../../introduction-1/databases/plants.plt/harv_idx_ws.md), [`frac_n_yld`](../../../introduction-1/databases/plants.plt/frac_n_yld.md), [`frac_p_yld`](../../../introduction-1/databases/plants.plt/frac_p_yld.md) via [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L334-L339), [pl_seed_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_seed_gro.f90#L28-L45), [pl_partition.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L81-L89), [pl_partition.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L106-L116), [pl_partition.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L144-L154)

#### Cutting, grain, tuber, and stover removal

[mgt_harvbiomass.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L37-L52) forms potential yield and applies the remaining-biomass check. The component removals are computed before pest stress, as shown in [mgt_harvbiomass.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L41-L46).

```fortran
      !! remove yield from seed, leaf, and stem - using hi_ovr for all parts
      hi_tot = hi_ovr * harveff
      harv_seed = hi_tot * pl_mass(j)%seed(ipl)
      harv_leaf = hi_tot * pl_mass(j)%leaf(ipl)
      harv_stem = hi_tot * pl_mass(j)%stem(ipl)
      pl_yield = harv_seed + harv_leaf + harv_stem
```

[mgt_harvbiomass.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L104-L114) subtracts the original amounts from seed, leaf, and stem but subtracts pest-adjusted yield from the total and aboveground pools. It adds clippings from that adjusted yield. These updates give different answers for aggregate and component losses under pest stress. Even at zero stress, adding clippings after deducting the same yield that is reported as export can over-credit residue. These are suspected mass-accounting bugs.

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $Y$, $Y_{\text{pot}}$ (kg/ha) | `pl_yield%m` | The same variable holds potential and then final yield |
| $h$ | `harvop_db(iharvop)%hi_ovr` | [harv\_idx](../../../introduction-1/management-practices/harv.ops/harv_idx.md) in `harv.ops` |
| $e$ | `harvop_db(iharvop)%eff` | [harv\_eff](../../../introduction-1/management-practices/harv.ops/harv_eff.md) in `harv.ops` |
| $s$ | `pcom(j)%plcur(ipl)%pest_stress` | Pest stress fraction of the plant |
| $A$ (kg/ha) | `pl_mass(j)%seed(ipl)`, `%leaf(ipl)`, `%stem(ipl)` | Standing pools before harvest |
| $L$, $L'$ | `pcom(j)%plg(ipl)%lai` | Updated in `mgt_harvbiomass` |
| $B$ (kg/ha) | `pl_mass(j)%seed(ipl)` or `%root(ipl)` | Pool harvested by `mgt_harvgrain` or `mgt_harvtuber` |
| $S$ (kg/ha) | `rsd_removed%m` | Local value in `mgt_harvresidue` |
| $R$ (kg/ha) | `pl_mass(j)%abg_rsd(ipl)%m` | Surface residue of the crop |
| $R_{\min}$ (kg/ha) | `harvop_db(iharvop)%bm_min` | [harv\_bm\_min](../../../introduction-1/management-practices/harv.ops/harv_bm_min.md) in `harv.ops` |

### Changes from SWAT 2009

SWAT 2009 described a single cut that left the plant growing, used the plant database index unless overridden, treated a zero or blank efficiency as full collection, and set back leaf area and accumulated heat units by the fraction removed. SWAT+ dispatches by tissue or residue type. The cutting branch uses the product of the entered harvest index and efficiency, with half that product controlling regrowth. Grain, tuber, and residue harvest have their own pool transfers.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
