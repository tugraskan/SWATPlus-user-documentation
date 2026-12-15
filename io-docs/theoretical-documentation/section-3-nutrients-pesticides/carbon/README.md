# Carbon

Land use changes and the intensification of agricultural production have dramatically altered nutrient flows, driving large inter-watershed and intra-watershed transfers of nitrogen (N), phosphorus (P), and carbon (C) with fertilizer, harvest products, and sediment runoff (Galloway et al., 2008). Soil organic matter (SOM) cycling couples C, N, and P dynamics through microbial decomposition, immobilization, and humification, directly controlling mineral N and P availability as well as soil organic C:N and C:P stoichiometry in SWAT+ (Arnold et al., 1998).

Conceptual and quantitative SOM models commonly divide soil organic C and N into pools with distinct turnover rates and C:N ratios (McGill et al., 1981; Parton et al., 1988; Verberne et al., 1990; Paul et al., 2006). Incubation studies also distinguish pools with differing turnover dynamics (Collins et al., 2000), although matching analytically separable soil fractions to theoretical model pools remains uncertain (Six et al., 2002; Bruun and Luxhoi, 2006).

In SWAT+, two active soil carbon simulation modes are supported alongside a legacy single-pool option:

* **Static soil carbon:** Fixed active and stable humic N and P pools with no explicit soil C pool dynamics, documented in [Nitrogen Mineralization and Decomposition](../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/README.md) and [Phosphorus Mineralization](../phosphorus/mineralization-and-decomposition-immobilization/README.md).
* **Dynamic CENTURY / SWAT-C model:** Active five-pool daily soil C, N, and P cycling (structural, metabolic, microbial biomass, slow humus, and passive humus) based on the SWAT-C implementation of Zhang et al. (2013), initialized per soil layer as described in [Initialization of Soil Nitrogen Levels](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md) and detailed in [Sub-model Description](sub-model-description.md).
* **One-pool C-FARM design:** Reserved in the carbon option switch (option 1, Kemanian and Stockle, 2010), not implemented in the active land-phase simulation routines (see [Analytical Solutions](analytical-solutions.md)).

### Source Code Implementation

**Classification: Overview.** This page owns no numbered equation. It owns the basin carbon-model switch declaration and the daily HRU land-phase dispatch sequence when dynamic CENTURY/SWAT-C carbon cycling is enabled. Individual process equations are owned by [Sub-model Description](sub-model-description.md) and [Changes from previous version](changes-from-previous-version.md).

| Process | Relationship to current SWAT+ code |
| --- | --- |
| Carbon model switch | Direct. Integer switch selects static nutrient pools (`0`), reserved unimplemented C-FARM (`1`), or active CENTURY/SWAT-C (`2`). |
| Daily HRU carbon dispatch | Direct. Calls biological mixing (when active), surface residue decomposition, subsurface residue transfer, and soil organic C/N/P transformations once per day when `cswat = 2`. |
| Pool initialization | Delegated. Initial `meta`, `str`, `lig`, `microb`, `hs`, and `hp` pools are set in soil nutrient initialization; see [3:1.1.1](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md). |

The basin carbon-model selector and tillage option selector are declared in [`basin_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_module.f90#L44-L49):

```fortran
        integer :: cswat = 0     !! carbon code: 0 = off (static), 1 = C-FARM (reserved,
                                 !! not implemented), 2 = dynamic CENTURY/SWAT-C model.
                                 !! numbering aligned with legacy SWAT as directed by Srinivasan.
                                 !!  = 0 Static soil carbon (old mineralization routines)
                                 !!  = 1 C-FARM one carbon pool model
                                 !!  = 2 Century model
```

When dynamic carbon cycling is enabled (`bsn_cc%cswat == 2`), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L396-L404) invokes biological mixing and the three daily CENTURY transformation routines after grazing and before nitrification:

```fortran
        if (bsn_cc%cswat == 2) then
          if (bmix_eff > 1.e-6 ) call mgt_biomix (ihru, bmix_eff)
          !! compute surface residue decomposition for each plant in community
          call cbn_surfrsd_decomp
          !! compute soil residue (roots and tilled in) decomposition
          call cbn_rsd_transfer      ! added by JC and FG, modified from nut_minrln.f90 and modified by fg to transfer soil residue to meta, str, lig
          !! compute mineralization and carbon pool transformations
          call cbn_zhang2
        end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Carbon model code | `bsn_cc%cswat` | [carbon](../../../introduction-1/basin-1/codes.bsn/carbon.md) (`0` = static, `1` = reserved C-FARM, `2` = CENTURY/SWAT-C) |
| Tillage carbon method selector | `bsn_cc%idc_till` | [idc_till](../../../introduction-1/basin-1/codes.bsn/idc_till.md) |
| Biological mixing dispatch | `mgt_biomix(ihru, bmix_eff)` | Triggered when `bmix_eff > 1.e-6` |
| Surface residue decomposition | `cbn_surfrsd_decomp` | Owned by [Sub-model Description](sub-model-description.md) |
| Soil residue pool transfer | `cbn_rsd_transfer` | Owned by [Sub-model Description](sub-model-description.md) |
| Soil C/N/P pool transformations | `cbn_zhang2` | Owned by [Sub-model Description](sub-model-description.md) and [Changes from previous version](changes-from-previous-version.md) |

### Related literature

Galloway et al. (2008) synthesize global anthropogenic C, N, and P transfers across watersheds, while Arnold et al. (1998) introduce SWAT watershed nutrient modeling. Multi-pool SOM frameworks (McGill et al., 1981; Parton et al., 1988; Verberne et al., 1990) and empirical/conceptual critiques (Collins et al., 2000; Six et al., 2002; Paul et al., 2006; Bruun and Luxhoi, 2006) motivated both Kemanian and Stockle (2010) (one-pool C-FARM) and Zhang et al. (2013) (five-pool SWAT-C/CENTURY integration adopted in active SWAT+).

### Changes from SWAT 2009

SWAT 2009 documented the single-pool C-FARM model of Kemanian and Stockle (2010). In current SWAT+, the `cswat = 1` C-FARM option is reserved and unimplemented; dynamic soil carbon modeling uses the five-pool CENTURY/SWAT-C formulation (`cswat = 2`) with separate surface residue decomposition, subsurface residue partitioning, and layer-by-layer organic C, N, and P fluxes.
