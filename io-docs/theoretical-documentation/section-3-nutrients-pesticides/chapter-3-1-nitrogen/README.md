# Chapter 3:1 Nitrogen

The complexity of the nitrogen cycle and nitrogen’s importance in plant growth have made this element the subject of much research. The nitrogen cycle is a dynamic system that includes the water, atmosphere, and soil. Plants require nitrogen more than any other essential element, excluding carbon, oxygen, and hydrogen. Nitrogen is modeled by SWAT+ in the soil profile and in the shallow aquifer across the following processes:

* [3:1.1 Nitrogen Cycle in the Soil](3-1.1-nitrogen-cycle-in-the-soil/README.md) — valence states, soil nitrogen pools, and [initialization](3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md)
* [3:1.2 Mineralization & Decomposition / Immobilization](3-1.2-mineralization-and-decomposition-immobilization/README.md) — temperature and water controls, [humus mineralization](3-1.2-mineralization-and-decomposition-immobilization/3-1.2.1-humus-mineralization.md), and [residue decomposition](3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md)
* [3:1.3 Nitrification & Ammonia Volatilization](3-1.3-nitrification-and-ammonia-volatilization.md)
* [3:1.4 Denitrification](3-1.4-denitrification.md)
* [3:1.5 Atmospheric Deposition](3-1.5-atmospheric-deposition/README.md) — [wet deposition in rainfall](3-1.5-atmospheric-deposition/3-1.5.1-nitrogen-in-rainfall.md) and [dry deposition](3-1.5-atmospheric-deposition/3-1.5.2-nitrogen-dry-deposition.md)
* [3:1.6 Fixation](3-1.6-fixation.md)
* [3:1.7 Upward Movement of Nitrate in Water](3-1.7-upward-movement-of-nitrate-in-water.md)
* [3:1.8 Leaching](3-1.8-leaching.md)
* [3:1.9 Nitrate in the Shallow Aquifer](3-1.9-nitrate-in-the-shallow-aquifer.md)

### Model Implementation

SWAT+ updates nitrogen daily in every soil layer of each hydrologic response unit (HRU). The [carbon](../../../introduction-1/basin-1/codes.bsn/carbon.md) setting in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/README.md) selects static or five-pool mineralization of organic nitrogen. Nitrification, volatilization, atmospheric deposition, plant uptake, and leaching work the same way with either.

Starting nitrate and the humus carbon-to-nitrogen ratio come from [nutrients.sol](../../../introduction-1/soils/nutrients.sol/README.md), chosen for each HRU through [soil_plant.ini](../../../introduction-1/initialization/soil_plant.ini/README.md). Organic carbon comes from [soils.sol](../../../introduction-1/soils/soils.sol/README.md), surface residue from [plant.ini](../../../introduction-1/landuse-and-management/plant.ini/README.md), and aquifer nitrate from [aquifer.aqu](../../../introduction-1/aquifers/aquifer.aqu/README.md).

### Changes from SWAT 2009

* A coupled carbon-nitrogen model is available as an alternative.
* Atmospheric deposition is given by deposition station, linked through the weather station.
* The coefficient for upward movement of nitrate is $0.05$ instead of $0.1$.
* Nitrate reaches the shallow aquifer without a separate delay, and none leaves with revap.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 3:1, pp. 182–205. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=206)
