# Chapter 2:4 Groundwater

Groundwater is water in the saturated zone of earth materials under positive pressure (greater than atmospheric pressure), whereas water in the overlying unsaturated soil profile is held at negative pressure by matric suction. The water table is the surface at which pore-water pressure equals atmospheric pressure. Water enters groundwater storage primarily by percolation past the bottom of the soil profile and by seepage from overlying surface-water or aquifer objects, and leaves primarily by baseflow discharge to streams, deeper seepage, capillary rise and deep-rooted plant uptake (revap), and groundwater pumping.

SWAT+ provides two groundwater representations: an object-based aquifer pathway (the focus of this chapter) and an optional spatially distributed gridded groundwater module.

* [Groundwater systems](2-4.1-groundwater-systems.md)
* [Aquifer water balance](2-4.2-shallow-aquifer/README.md)
* [Deeper aquifers](2-4.3-deep-aquifer.md)

### Model Implementation

SWAT+ reads the groundwater module switch from [gwflow in codes.bsn](../../../introduction-1/basin-1/codes.bsn/gwflow.md). When active and the river-cell input file is present and non-empty, SWAT+ simulates the spatially distributed gridded groundwater module instead of standard one-dimensional aquifer objects; otherwise, it falls back to standard one-dimensional aquifer routing.

For each standard aquifer object, physical, hydraulic, threshold, and initial water-quality properties are supplied by [aquifer.aqu](../../../introduction-1/aquifers/aquifer.aqu/README.md). The older [initial.aqu](../../../introduction-1/aquifers/initial.aqu/README.md) file is still read as a legacy stub, while active initial pesticide, pathogen, salt, and general constituent pointers are read from [initial.aqu\_cs](../../../introduction-1/initialization/initial.aqu_cs/README.md). Downstream routing connections for baseflow discharge and deep aquifer seepage are defined in [aquifer.con](../../../introduction-1/connectivity/README.md), optional distribution of aquifer baseflow across multiple linked channels is configured in [aqu\_cha.lin](../../../introduction-1/connectivity/aqu_cha.lin.md), and groundwater pumping points of diversion are registered in [point\_of\_diver.wro](../../../introduction-1/water-allocation/point_of_diver.wro/README.md).

Each simulation day, standard one-dimensional aquifer objects convert incoming routed water into recharge depth, add recharge to storage, process water-allocation pumping withdrawals if registered as a point of diversion, update water-table depth, compute baseflow discharge, compute deep seepage, and evaluate revap.

### Changes from SWAT 2009

* SWAT+ replaces the SWAT 2009 HRU-attached shallow and deep aquifer storage inside each HRU with standalone aquifer objects routed through the watershed connectivity network.
* An optional spatially distributed gridded groundwater module can replace standard one-dimensional aquifer routing when configured and supported by its river-cell input file.
* Groundwater pumping is handled through the water-allocation point-of-diversion framework rather than fixed HRU groundwater removal parameters.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 2:4, p. 168. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=191)
