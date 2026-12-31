# Chapter 2:3 Soil Water

Water entering the soil profile may be held in soil storage, removed by plant root uptake and soil evaporation, or routed out of the profile through vertical percolation, bypass flow, lateral subsurface flow, or tile drainage. Of these pathways, plant water uptake removes the largest share of water entering the soil profile in most vegetated landscapes. Water that percolates past the bottom of the soil profile enters the vadose zone and recharges connected aquifers, while water exceeding profile saturation capacity can redistribute upward and return to the land surface or surface storage. This chapter covers:

* [2:3.0 Soil Profile Initialization](2-3.0-soil-profile-initialization.md)
* [2:3.1 Soil Structure](2-3.1-soil-structure.md)
* [2:3.2 Percolation](2-3.2-percolation.md)
* [2:3.3 Bypass Flow](2-3.3-bypass-flow.md)
* [2:3.4 Perched Water Table](2-3.4-perched-water-table.md)
* [2:3.5 Lateral Flow](2-3.5-lateral-flow/README.md)
* [2:3.6 Tile Drainage](2-3.6-tile-drainage.md)

### Model Implementation

Soil-profile geometry and hydraulic properties come from [soils.sol](../../../introduction-1/soils/soils.sol/README.md), while hydrologic and topographic controls—such as percolation coefficient, lateral flow travel time and multiplier, slope steepness, and lateral slope length—come from [hydrology.hyd](../../../introduction-1/hydrology/hydrology.hyd/README.md) and [topography.hyd](../../../introduction-1/hydrology/topography.hyd/README.md). Three switches in codes.bsn control optional soil-water mechanisms: [crack](../../../introduction-1/basin-1/codes.bsn/crack.md) enables crack-volume estimation and bypass flow, [wtable](../../../introduction-1/basin-1/codes.bsn/wtable.md) selects between the original storage-ratio water-table depth method and the variable DRAINMOD water-table update, and [tiledrain](../../../introduction-1/basin-1/codes.bsn/tiledrain.md) selects between the drawdown-days tile equation and the DRAINMOD Hooghoudt/Kirkham tile equations when subsurface drains from [tiledrain.str](../../../introduction-1/structural-practices/tiledrain.str/README.md) are assigned through [tile](../../../introduction-1/landuse-and-management/landuse.lum/tile.md) in landuse.lum.

Each day, after crack volume (if enabled), evapotranspiration, and surface runoff or wetland/paddy storage are updated, SWAT+ adds daily infiltration (plus applied irrigation on unponded HRUs and any overland run-on infiltration) to the soil profile. If crack flow is enabled, bypass flow runs first and is subtracted from incoming water. Remaining water routes downward through soil layers in slugs of up to 1000 mm, computing percolation, lateral flow, and tile flow whenever layer water exceeds field capacity, and any water exceeding saturation is redistributed upward (returning to surface runoff or ponded storage if the profile remains saturated). When the second soil layer is unfrozen, SWAT+ updates the shallow water-table depth and evaluates tile drainage, and later in the daily step applies subsurface storage lag to lateral and tile flows.

### Changes from SWAT 2009

* Organizes soil-water routing into dedicated switches for crack bypass flow, water-table depth method, and tile-drainage formulation.
* Adds automatic routing of soil water in slugs of up to 1000 mm through the layered profile, optional gridded groundwater soil transfer, and upward redistribution of excess water above saturation into surface runoff or ponded wetland/paddy storage.
* Incorporates subsurface tile drainage through reusable structural-practice records linked via land-use management.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 2, Chapter 3 (Soil Water), pp. 146–167. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=169)
