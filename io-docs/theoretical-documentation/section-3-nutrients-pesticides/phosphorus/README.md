# Phosphorus

Although plant phosphorus demand is considerably less than nitrogen demand, phosphorus is required for many essential functions. The most important of these is its role in energy storage and transfer. Energy obtained from photosynthesis and metabolism of carbohydrates is stored in phosphorus compounds for later use in growth and reproductive processes.

This chapter describes the soil phosphorus pools and their transformations:

* [Phosphorus Cycle](phosphorus-cycle/README.md) and [Initialization of Soil Phosphorus Levels](phosphorus-cycle/initialization-of-soil-phosphorus-levels.md)
* [Mineralization, Decomposition and Immobilization](mineralization-and-decomposition-immobilization/README.md)
* [Sorption of Inorganic P](sorption-of-inorganic-p.md)
* [Leaching](leaching.md)
* [Phosphorus in the Shallow Aquifer](phosphorus-in-the-shallow-aquifer.md)

The organic phosphorus pools follow the carbon option selected for the simulation: the static-carbon option uses a humus active/stable pool pair with fresh residue decomposition, while the Century-based option couples organic carbon, nitrogen, and phosphorus pools (see [Carbon](../carbon/README.md)). The inorganic phosphorus pools and their sorption are the same in both options.

### Model Implementation

SWAT+ updates the phosphorus pools of each hydrologic response unit (HRU) every day. The [carbon](../../../introduction-1/basin-1/codes.bsn/carbon.md) setting in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/README.md) determines how organic phosphorus is mineralized, and the [soil_p](../../../introduction-1/basin-1/codes.bsn/soil_p.md) setting selects the original or the dynamic treatment of inorganic phosphorus. Initial values come from [nutrients.sol](../../../introduction-1/soils/nutrients.sol/README.md), and the soluble phosphorus concentration of each shallow aquifer from [aquifer.aqu](../../../introduction-1/aquifers/aquifer.aqu/README.md).

### Changes from SWAT 2009

* A coupled carbon-nitrogen-phosphorus model is available as an alternative for the organic pools.
* The dynamic inorganic phosphorus routine of Vadas and White (2010) is available as an option.
* The shallow-aquifer concentration is set for each aquifer object.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 3:2, pp. 206–219. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=230)
