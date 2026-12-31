# Sediment

Erosion is the wearing down of a landscape over time. It includes the detachment, transport, and deposition of soil particles by the erosive forces of raindrops and surface flow of water.

A land area contains rills and channels. Raindrop impact can detach soil particles on unprotected land surfaces between rills and initiate transport of these particles to the rills. From the small rills, the particles move to larger rills, then into ephemeral channels, and then into continuously flowing rivers. Entrainment and deposition of particles can occur at any point along the path. When erosion occurs without human influence, it is called geologic erosion. Accelerated erosion occurs when human activity increases the rate of erosion.

Erosion is a matter of concern to watershed and natural resource managers. Two of the main reasons reservoirs are built are water supply and flood control. Erosion upstream of a reservoir deposits sediment in the bottom of the reservoir, which lowers the reservoir's water-holding capacity and consequently its usefulness for both of these purposes. The soil surface is the part of the soil profile highest in organic matter and nutrients. Organic matter forms complexes with soil particles so that erosion of the soil particles will also remove nutrients. Excessive erosion can deplete soil reserves of nitrogen and phosphorus needed by plants to grow, and extreme erosion can degrade the soil to the point that it is unable to support plant life. If erosion is severe and widespread enough, the water balance of a watershed can be altered, because most water is lost from a watershed via evapotranspiration.

Erosion caused by rainfall and runoff is computed with the Modified Universal Soil Loss Equation (MUSLE) (Williams, 1975b), a modified version of the Universal Soil Loss Equation (USLE) developed by Wischmeier and Smith (1965, 1978). USLE predicts average annual gross erosion as a function of rainfall energy. In MUSLE, the rainfall energy factor is replaced with a runoff factor. This improves sediment yield prediction, eliminates the need for delivery ratios, and allows the equation to be applied to individual storm events. Sediment yield prediction is improved because runoff is a function of antecedent moisture condition as well as rainfall energy. Delivery ratios (the sediment yield at any point along the channel divided by the source erosion above that point) are required by USLE because the rainfall factor represents energy used in detachment only. Delivery ratios are not needed with MUSLE because the runoff factor represents energy used in detaching and transporting sediment.

This chapter covers:

* [MUSLE](musle/README.md): the Modified Universal Soil Loss Equation and its soil erodibility, cover and management, support practice, topographic, and coarse fragment factors.
* [USLE](usle/README.md): the original Universal Soil Loss Equation and the rainfall erodibility index.
* [Snow Cover Effects](snow-cover-effects.md): the lower erosive power of rain and runoff when snow covers the soil.
* [Sediment Lag in Surface Runoff](sediment-lag-in-surface-runoff.md): storage and delayed release of sediment.
* [Sediment in Lateral & Groundwater Flow](sediment-in-lateral-and-groundwater-flow.md): sediment carried by subsurface flow.

### Model Implementation

With a daily time step, SWAT+ uses MUSLE to calculate sediment yield for each hydrologic response unit (HRU) on days with surface runoff. It uses the day's runoff before any lag is applied. USLE soil loss is calculated for comparison only.

* Soil erodibility comes from [soils.sol](../../../introduction-1/soils/soils.sol/README.md), the support practice factor from [cons\_practice.lum](../../../introduction-1/landuse-and-management/cons_practice.lum/README.md), and slope and slope length from [topography.hyd](../../../introduction-1/hydrology/topography.hyd/README.md). The residue and biomass weights in the cover and management factor come from [plants.plt](../../../introduction-1/databases/plants.plt/README.md).
* Lateral and tile flow add sediment at the constant concentration [lat\_sed](../../../introduction-1/hydrology/hydrology.hyd/lat_sed.md) in [hydrology.hyd](../../../introduction-1/hydrology/hydrology.hyd/README.md).
* The combined sediment load is then lagged using [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in [parameters.bsn](../../../introduction-1/basin-1/parameters.bsn/README.md).
* With a sub-daily [step](../../../introduction-1/simulation-settings/time.sim/step.md) in [time.sim](../../../introduction-1/simulation-settings/time.sim/README.md) and the Green & Ampt option ([gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md)) in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/README.md), the sediment load is calculated from raindrop splash and overland flow erosion in each time step, instead of from MUSLE and subsurface flow.

### Changes from SWAT 2009

* The cover and management factor is calculated from the residue and aboveground biomass of every plant in the HRU, instead of from surface residue and a minimum factor for one land cover.
* Sediment in subsurface flow is calculated for lateral and tile flow, instead of lateral and groundwater flow.
* Raindrop splash and overland flow erosion can be calculated at a sub-daily time step.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1, pp. 251–252. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=276)
* Williams, J. R. (1975b). Sediment-yield prediction with universal equation using runoff energy factor. In *Present and Prospective Technology for Predicting Sediment Yield and Sources*, ARS-S-40, USDA Agricultural Research Service, 244–252.
* Wischmeier, W. H., and D. D. Smith. (1965). *Predicting Rainfall-Erosion Losses from Cropland East of the Rocky Mountains*. Agriculture Handbook No. 282, USDA Agricultural Research Service.
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
