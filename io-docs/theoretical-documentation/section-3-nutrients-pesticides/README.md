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

**Classification: Overview.** This section overview owns no numbered theory equations. It owns the end-of-day HRU nutrient balance input flux summary recorded after daily land-phase transformations, grazing, fertilization, biological N fixation, and groundwater-soil nutrient exchange. Individual process equations and routine dispatches are owned by the five chapter overviews and process pages linked above.

| Process | Relationship to current SWAT+ code |
| --- | --- |
| Nitrogen cycling | Active. Dispatches initialization, mineralization (`cswat = 0` or `2`), nitrification/volatilization, deposition, and leaching per HRU; see [Chapter 3:1](chapter-3-1-nitrogen/README.md). |
| Phosphorus cycling | Active. Dispatches mineralization, sorption (`sol_P_model = 0` or `1`), and soluble/sediment P loss; see [Chapter 3:2](phosphorus/README.md). |
| Pesticides | Active. Loops over simulated basin pesticides for wash-off, plant uptake, degradation/metabolites, leaching, and runoff/sediment loss; see [Chapter 3:3](pesticides/README.md). |
| Bacteria / pathogens | Active. Loops over simulated pathogens for leaching, runoff/sediment transport, wash-off, and die-off/regrowth; see [Chapter 3:4](bacteria/README.md). |
| Carbon cycling | Active (`cswat = 2`) or inactive (`cswat = 0`). One-pool `cswat = 1` is reserved/unimplemented; see [Chapter 3:5](carbon/README.md). |
| End-of-day HRU nutrient flux summary | Direct. Copies accumulated grazing, fertilizer, fixation, and groundwater-soil N and P fluxes into the daily HRU nutrient balance output record. |

At the end of daily HRU land-phase processing, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L779-L785) records the external and plant-coupled N and P mass fluxes in the HRU daily nutrient balance structure:

```fortran
        hnb_d(j)%grazn = grazn
        hnb_d(j)%grazp = grazp
        hnb_d(j)%fertn = fertn
        hnb_d(j)%fertp = fertp
        hnb_d(j)%fixn = fixn
        hnb_d(j)%gwsoiln = gwsoiln(j) !rtb gwflow
        hnb_d(j)%gwsoilp = gwsoilp(j) !rtb gwflow
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Grazing N and P inputs (kg/ha) | `hnb_d(j)%grazn`, `hnb_d(j)%grazp` | Accumulated daily during grazing (`pl_graze`) and output in `hru_nb_day` |
| Applied fertilizer N and P (kg/ha) | `hnb_d(j)%fertn`, `hnb_d(j)%fertp` | Accumulated during fertilization operations (`pl_fert`) |
| Biological N fixation (kg N/ha) | `hnb_d(j)%fixn` | Set daily by plant N fixation; see [Fixation](chapter-3-1-nitrogen/3-1.6-fixation.md) |
| Groundwater-to-soil N and P flux (kg/ha) | `hnb_d(j)%gwsoiln`, `hnb_d(j)%gwsoilp` | Supplied by the gridded groundwater module (`gwflow`) when active |

### Related literature

Arnold et al. (1998) provide the foundational SWAT framework for watershed-scale nutrient, pesticide, and microbial routing. Chapter-specific literature is cited on each chapter overview and process page.

### Changes from SWAT 2009

Relative to SWAT 2009, SWAT+ replaces fixed persistent/less-persistent bacteria pools with a user-defined pathogen list, adds parent-daughter pesticide metabolite tracking, integrates the five-pool CENTURY/SWAT-C carbon option (`cswat = 2`), adds Vadas-White dynamic P sorption (`sol_P_model = 1`), and adds groundwater-soil N and P exchange (`gwflow`).
