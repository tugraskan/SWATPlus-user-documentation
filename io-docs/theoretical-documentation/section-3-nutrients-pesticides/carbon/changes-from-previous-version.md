# Changes from previous version

SWAT+ provides two active modes for simulating soil organic matter (SOM) and nutrient mineralization: the traditional static organic N and P routine inherited from earlier SWAT versions and the dynamic five-pool CENTURY/SWAT-C carbon model (Parton et al., 1988; Zhang et al., 2013). The earlier single-pool C-FARM option (Kemanian and Stöckle, 2010) is reserved in the control codes but is not implemented.

In the static mode, SWAT+ tracks separate soil organic N pools (fresh, active humic, and stable humic) and soil organic P pools (fresh and humic) without simulating the turnover of soil organic carbon. Residue decomposition in static mode allocates $20\%$ of decomposed residue N and P to humic N or P and $80\%$ directly to soil nitrate ($\text{NO}_{3}^{-}$) and labile mineral P, with no mineral N or P immobilization during decomposition. Nitrogen and phosphorus decompose separately, apart from the common effect of soil moisture and temperature and the indirect control through the residue C:N and C:P ratios.

In the active CENTURY/SWAT-C mode, SWAT+ explicitly tracks surface plant residue and five below-ground organic pools per soil layer (structural litter, metabolic litter, microbial biomass, slow humus, and passive humus), along with structural lignin mass and C, N, and P contents. Several key process differences distinguish the CENTURY/SWAT-C implementation from the static model:

* **Mineralization to ammonium and sequential immobilization:** Net organic N mineralization releases ammonium ($\text{NH}_{4}^{+}$) directly rather than nitrate ($\text{NO}_{3}^{-}$). When residue decomposition creates net microbial N demand (negative net mineralization), microbes immobilize $\text{NH}_{4}^{+}$ first and draw from $\text{NO}_{3}^{-}$ only to satisfy any remaining demand before nitrification runs. This may increase volatilization of ammonium, which is closely linked to nitrification. Because mineralization and immobilization are calculated explicitly, changes in mineral nitrate should be simulated more realistically.
* **Persistent tillage acceleration:** Tillage operations trigger a multi-day enhancement period in the top disturbed soil layers, during which soil organic matter decomposition is accelerated for a user-defined number of days.
* **Coupled carbon–nitrogen runoff transport:** In addition to sediment-bound organic N and organic P transport, the dynamic carbon model calculates daily soil organic C loss with surface runoff, lateral flow, vertical percolation, and eroded sediment on days with surface runoff (see [Organic N in Surface Runoff](../../section-4-erosion/nutrient-transport/organic-n-in-surface-runoff/README.md)).

### Model Implementation

The method is chosen with the [carbon](../../../introduction-1/basin-1/codes.bsn/carbon.md) setting in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/README.md). How long tillage speeds up decomposition is set in [carbon.bsn](../../../introduction-1/carbon/carbon.bsn/README.md). The equations are on the [Sub-model Description](sub-model-description.md) page and its subpages.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Organic carbon losses only on runoff days:** With the dynamic model, the organic carbon carried by lateral flow and percolation is calculated only on days with surface runoff, so losses on other days are not counted (from source reading).

</details>

### Changes from SWAT 2009

* Soil organic carbon is simulated explicitly in five pools.
* Net mineralization produces ammonium instead of nitrate, and microbes can take up mineral nitrogen.
* Tillage speeds up decomposition for a set number of days.
* Organic carbon lost with runoff, sediment, and water movement is calculated.

### Related literature

* Kemanian, A. R., and C. O. Stöckle. (2010). C-Farm: A simple model to estimate the carbon balance of soil profiles. *European Journal of Agronomy*, 32, 22–29.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:5.2, pp. 243–244. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=267)
* Parton, W. J., J. W. B. Stewart, and C. V. Cole. (1988). Dynamics of C, N, P and S in grassland soils: A model. *Biogeochemistry*, 5, 109–131.
* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: Model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
