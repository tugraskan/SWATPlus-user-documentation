# Sediment

Erosion is the wearing down of a landscape over time. It includes the detachment, transport, and deposition of soil particles by the erosive forces of raindrops and surface flow of water.

A land area contains rills and channels. Raindrop impact can detach soil particles on unprotected land surfaces between rills and initiate transport of these particles to the rills. From the small rills, the particles move to larger rills, then into ephemeral channels, and then into continuously flowing rivers. Entrainment and deposition of particles can occur at any point along the path. When erosion occurs without human influence, it is called geologic erosion. Accelerated erosion occurs when human activity increases the rate of erosion.

Erosion is a matter of concern to watershed and natural resource managers. Two of the main reasons reservoirs are built are water supply and flood control. Erosion upstream of a reservoir deposits sediment in the bottom of the reservoir, which lowers the reservoir's water-holding capacity and consequently its usefulness for both of these purposes. The soil surface is the part of the soil profile highest in organic matter and nutrients. Organic matter forms complexes with soil particles so that erosion of the soil particles will also remove nutrients. Excessive erosion can deplete soil reserves of nitrogen and phosphorus needed by plants to grow, and extreme erosion can degrade the soil to the point that it is unable to support plant life. If erosion is severe and widespread enough, the water balance of a watershed can be altered, because most water is lost from a watershed via evapotranspiration.

Erosion caused by rainfall and runoff is computed with the Modified Universal Soil Loss Equation (MUSLE) (Williams, 1975b), a modified version of the Universal Soil Loss Equation (USLE) developed by Wischmeier and Smith (1965, 1978). USLE predicts average annual gross erosion as a function of rainfall energy. In MUSLE, the rainfall energy factor is replaced with a runoff factor. This improves sediment yield prediction, eliminates the need for delivery ratios, and allows the equation to be applied to individual storm events. Sediment yield prediction is improved because runoff is a function of antecedent moisture condition as well as rainfall energy. Delivery ratios (the sediment yield at any point along the channel divided by the source erosion above that point) are required by USLE because the rainfall factor represents energy used in detachment only. Delivery ratios are not needed with MUSLE because the runoff factor represents energy used in detaching and transporting sediment.

This chapter covers:

* [MUSLE](musle/README.md) — Modified Universal Soil Loss Equation and its erodibility, cover and management, support practice, topographic, and coarse fragment factors.
* [USLE](usle/README.md) — Universal Soil Loss Equation diagnostic estimate and rainfall erodibility index.
* [Snow Cover Effects](snow-cover-effects.md) — attenuation of erosion when snow cover is present.
* [Sediment Lag in Surface Runoff](sediment-lag-in-surface-runoff.md) — storage and release lag for upland sediment yield.
* [Sediment in Lateral & Groundwater Flow](sediment-in-lateral-and-groundwater-flow.md) — sediment carried in subsurface lateral and tile flow.

### Model Implementation

During each simulation day, for each hydrologic response unit (HRU) with positive surface runoff and peak runoff rate, SWAT+ calculates the rainfall erodibility index and, when the Green & Ampt infiltration option is enabled, evaluates raindrop splash and overland-flow detachment for each time step. On days with positive surface runoff and peak runoff rate, it then updates the cover and management factor and computes daily MUSLE sediment yield (along with the diagnostic USLE soil loss for comparison only). Later in the daily HRU step, SWAT+ adds sediment carried by lateral and tile flow and routes sediment yield through surface storage lag. Because surface runoff lag is deferred until after peak-rate and erosion calculations, those calculations operate on unlagged daily surface runoff.

Known source-code issues affecting individual processes—including the snow-cover attenuation branch, sediment lag double subtraction, lateral and tile sediment double counting, and calibration disconnects for support practice, slope, and slope length—are documented on the corresponding process pages.

### Changes from SWAT 2009

* Replaces the single-species empirical cover and management factor relationship with an exponential residue-and-biomass formulation summed across the plants in an HRU plant community.
* Adds raindrop splash and overland-flow detachment calculations when the Green & Ampt infiltration option is active (on both daily and sub-daily time steps).
* Evaluates peak runoff rate, rainfall erodibility, and upland sediment yield using unlagged daily surface runoff before surface runoff lag is applied later in the HRU step.
* Routes subsurface sediment contributions using lateral flow and tile drainage rather than lateral flow and groundwater flow.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1, pp. 251–252. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=276)
* Williams, J. R. (1975b). Sediment-yield prediction with universal equation using runoff energy factor. In *Present and Prospective Technology for Predicting Sediment Yield and Sources*, ARS-S-40, USDA Agricultural Research Service, 244–252.
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
* Wischmeier, W. H., and D. D. Smith. (1965). *Predicting Rainfall-Erosion Losses from Cropland East of the Rocky Mountains*. Agriculture Handbook No. 282, USDA Agricultural Research Service.
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
