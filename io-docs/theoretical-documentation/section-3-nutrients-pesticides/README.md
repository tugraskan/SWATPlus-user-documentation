# Section 3: Nutrients/Pesticides

<figure><img src="../../.gitbook/assets/image.png" alt=""><figcaption></figcaption></figure>

The fate and transport of nutrients, pesticides, pathogens, and organic matter in a watershed depend on biochemical transformations and partitioning within the HRU soil-plant environment. SWAT+ tracks mineral and organic pools of nitrogen and phosphorus, foliar and soil pesticide masses including metabolites, user-defined pathogen populations, and optionally explicit soil organic carbon pools on a daily basis within every HRU.

Section 3 reviews the land-phase transformation, uptake, leaching, and aquifer processes across five chapters:

* [Chapter 3:1 Nitrogen](chapter-3-1-nitrogen/README.md): Initialization, humus and residue mineralization/immobilization, nitrification and ammonia volatilization, denitrification, atmospheric deposition, plant uptake/fixation dispatch, upward evaporative movement, leaching dispatch, and shallow-aquifer nitrate routing.
* [Chapter 3:2 Phosphorus](phosphorus/README.md): Initialization of soil organic and mineral P pools, static humus and residue mineralization, inorganic P sorption/desorption (both legacy and Vadas-White dynamic equilibrium options), leaching dispatch, and shallow-aquifer soluble P.
* [Chapter 3:3 Pesticides](pesticides/README.md): Foliar wash-off, first-order foliar and soil degradation with optional temperature adjustment and daughter metabolite formation, and leaching dispatch.
* [Chapter 3:4 Bacteria](bacteria/README.md): User-defined pathogen pools, foliar wash-off, first-order die-off and regrowth with QUAL2E temperature adjustment, and surface-layer leaching.
* [Chapter 3:5 Carbon](carbon/README.md): Basin carbon mode selection (static mode, reserved one-pool C-FARM design, and active five-pool CENTURY/SWAT-C cycling).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Nitrogen cycling | — | Active. Dispatches initialization, mineralization (`cswat = 0` or `2`), nitrification/volatilization, deposition, and leaching per HRU; see [Chapter 3:1](chapter-3-1-nitrogen/README.md). |
| Phosphorus cycling | — | Active. Dispatches mineralization, sorption (`sol_P_model = 0` or `1`), and soluble/sediment P loss; see [Chapter 3:2](phosphorus/README.md). |
| Pesticides | — | Active. Loops over simulated basin pesticides for wash-off, plant uptake, degradation/metabolites, leaching, and runoff/sediment loss; see [Chapter 3:3](pesticides/README.md). |
| Bacteria / pathogens | — | Active. Loops over simulated pathogens for leaching, runoff/sediment transport, wash-off, and die-off/regrowth; see [Chapter 3:4](bacteria/README.md). |
| Carbon cycling | — | Active (`cswat = 2`) or inactive (`cswat = 0`). One-pool `cswat = 1` is reserved/unimplemented; see [Chapter 3:5](carbon/README.md). |
| End-of-day HRU nutrient flux summary | — | Direct. Copies accumulated grazing (`hnb_d(j)%grazn`, `grazp`), fertilizer (`fertn`, `fertp`), biological N fixation (`fixn`; see [Fixation](chapter-3-1-nitrogen/3-1.6-fixation.md)), and gridded groundwater-soil (`gwsoiln`, `gwsoilp`, when `gwflow` is active) fluxes into the daily HRU nutrient balance structure `hnb_d(j)`. |

At the end of daily HRU land-phase processing, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L779-L785) records the external and plant-coupled N and P mass fluxes (`kg/ha`) in `hnb_d(j)`:

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L779-L785)

```fortran
        hnb_d(j)%grazn = grazn
        hnb_d(j)%grazp = grazp
        hnb_d(j)%fertn = fertn
        hnb_d(j)%fertp = fertp
        hnb_d(j)%fixn = fixn
        hnb_d(j)%gwsoiln = gwsoiln(j) !rtb gwflow
        hnb_d(j)%gwsoilp = gwsoilp(j) !rtb gwflow
```

### Changes from SWAT 2009

Relative to SWAT 2009, SWAT+ replaces fixed persistent/less-persistent bacteria pools with a user-defined pathogen list, adds parent-daughter pesticide metabolite tracking, integrates the five-pool CENTURY/SWAT-C carbon option (`cswat = 2`), adds Vadas-White dynamic P sorption (`sol_P_model = 1`), and adds groundwater-soil N and P exchange (`gwflow`).

### Related literature

* Arnold, J. G., R. Srinivasan, R. S. Muttiah, and J. R. Williams. (1998). Large area hydrologic modeling and assessment: Part I. Model development. *Journal of the American Water Resources Association*, 34(1), 73–89. [DOI](https://doi.org/10.1111/j.1752-1688.1998.tb05961.x)
* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/j.1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
