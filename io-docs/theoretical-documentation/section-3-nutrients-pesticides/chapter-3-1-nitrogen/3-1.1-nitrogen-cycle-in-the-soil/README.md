# 3:1.1 Nitrogen Cycle in the Soil

The three major forms of nitrogen in mineral soils are organic nitrogen associated with humus, mineral forms of nitrogen held by soil colloids, and mineral forms of nitrogen in solution. Nitrogen may be added to the soil by fertilizer, manure or residue application, fixation by symbiotic or nonsymbiotic bacteria, and rain. Nitrogen is removed from the soil by plant uptake, leaching, volatilization, denitrification, and erosion. Figure 3:1-1 shows the major components of the nitrogen cycle.

![Figure 3:1-1: The nitrogen cycle.](../../../../.gitbook/assets/nit2.jpg)

Nitrogen is considered to be an extremely reactive element. The highly reactive nature of nitrogen results from its ability to exist in a number of valence states. The valence state or oxidation state describes the number of electrons orbiting the nucleus of the nitrogen atom relative to the number present in an electronically neutral atom. The valence state will be positive as the atom loses electrons and will be negative as the atom gains electrons. Examples of nitrogen in different valence states are:

| State | Oxidation Number | Formula | Compound |
| --- | --- | --- | --- |
| most oxidized | +5 | $\text{NO}_{3}^{-}$ | nitrate |
| | +4 | $\text{NO}_{2}$ | nitrogen dioxide |
| | +3 | $\text{NO}_{2}^{-}$ | nitrite |
| | +2 | $\text{NO}$ | nitrogen monoxide (gas) |
| | +1 | $\text{N}_{2}\text{O}$ | nitrous oxide (laughing gas) |
| | 0 | $\text{N}_{2}$ | $\text{N}_{2}$ gas or elemental $\text{N}$ |
| | -1 | $\text{NH}_{4}\text{OH}$ | hydroxylamine |
| | -2 | $\text{N}_{2}\text{H}_{4}$ | hydrazine |
| most reduced | -3 | $\text{NH}_{3}$ or $\text{NH}_{4}^{+}$ | ammonia gas or ammonium |

The ability of nitrogen to vary its valence state makes it a highly mobile element. Predicting the movement of nitrogen between the different pools in the soil is critical to the successful management of this element in the environment.

In its default static-carbon configuration, SWAT+ monitors five different pools of nitrogen in the soil (Figure 3:1-2). Two pools are inorganic forms of nitrogen, $\text{NH}_{4}^{+}$ and $\text{NO}_{3}^{-}$, while the other three pools are organic forms of nitrogen. Fresh organic N is associated with crop residue and microbial biomass, whereas the active and stable organic N pools are associated with soil humus. The organic nitrogen associated with humus is partitioned into two pools to account for differences in availability of humic substances for mineralization. When coupled carbon–nitrogen cycling is enabled, soil organic matter and residue nitrogen are instead distributed across structural, metabolic, microbial, slow humus, and passive humus pools (described in [Carbon](../../carbon/README.md)).

![Figure 3:1-2: SWAT+ soil nitrogen pools and processes that move nitrogen in and out of pools.](../../../../.gitbook/assets/nit3.jpg)

Initial concentrations and pool partitioning are described in [Initialization of Soil Nitrogen Levels](3-1.1.1-initialization-of-soil-nitrogen-levels.md).

### Source Code Implementation

**Classification: Conceptual Overview & Pool State Representation**

All soil nitrogen state variables reside on the global HRU organic–mineral soil structure `soil1` defined in `organic_mineral_mass_module`:

* **Mineral N pools (`mn`):** layer-indexed `no3` and `nh4` (`kg N/ha`), shared by all carbon modes (`bsn_cc%cswat = 0` or `2`), declared in [`organic_mineral_mass_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L89):

```fortran
        type (mineral_nitrogen), dimension(:), allocatable :: mn    !       |mineral n pool dimensioned by layer
```

* **Static-carbon organic N pools (`bsn_cc%cswat == 0`):** per-plant layer fresh soil residue (`soil1(j)%pl(ipl)%rsd(ly)` split into above-ground-incorporated `%abg%n` and below-ground `%blg%n`), surface residue (`pl_mass(j)%abg_rsd(ipl)%n`), and active/stable humic pools declared in [`organic_mineral_mass_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L108-L109):

```fortran
        type (organic_mass), dimension(:), allocatable :: hact      !       |active humus for old mineralization model dimensioned by layer
        type (organic_mass), dimension(:), allocatable :: hsta      !       |stable humus for old mineralization model dimensioned by layer
```

* **Coupled C–N organic N pools (`bsn_cc%cswat == 2`):** metabolic (`meta`), structural (`str`, further divided into `lig` and `nonlig`), microbial (`microb`), slow humus (`hs`), and passive humus (`hp`) pools, governed by [`carbon`](../../../../introduction-1/basin-1/codes.bsn/carbon.md) in `codes.bsn` and documented in [Carbon](../../carbon/README.md).

Pool initialization is implemented in [Initialization of Soil Nitrogen Levels](3-1.1.1-initialization-of-soil-nitrogen-levels.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Inorganic N pools ($\text{NO}_{3}^{-}$, $\text{NH}_{4}^{+}$) | `soil1(j)%mn(ly)%no3`, `soil1(j)%mn(ly)%nh4` | Layer mineral N pools ($\text{kg N}\,\text{ha}^{-1}$) |
| Active & stable humic organic N | `soil1(j)%hact(ly)%n`, `soil1(j)%hsta(ly)%n` | Static-carbon humus pools (`cswat == 0`, $\text{kg N}\,\text{ha}^{-1}$) |
| Fresh residue N pools | `soil1(j)%pl(ipl)%rsd(ly)`, `pl_mass(j)%abg_rsd(ipl)%n` | Per-plant subsurface and surface crop residue pools ($\text{kg N}\,\text{ha}^{-1}$) |

### Changes from SWAT 2009

* SWAT+ stores surface and subsurface fresh residue nitrogen per plant in `pl_mass(j)%abg_rsd(ipl)` and `soil1(j)%pl(ipl)%rsd(ly)` rather than a single layer-averaged HRU fresh organic N array.
* Coupled Century/Zhang organic pools (`cswat == 2`) coexist alongside the classic five-pool nitrogen model (`cswat == 0`).

### Related literature

* Neitsch et al. (2011), Section 3:1.1, introduce soil nitrogen forms, oxidation states, and the five SWAT soil nitrogen pools.
