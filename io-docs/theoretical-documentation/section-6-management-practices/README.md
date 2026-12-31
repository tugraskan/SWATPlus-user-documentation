# Section 6: Management Practices

<figure><img src="../../.gitbook/assets/image (3).png" alt="Four jigsaw-puzzle panels showing cattle grazing near tall grass, a wheel-line irrigation system in a green field with mountains behind, horses grazing in a sunlit pasture, and a ripening grain field"><figcaption></figcaption></figure>

Quantifying the impact of land management and land use on water supply and quality is a primary focus of environmental modeling. Land management changes when plant cover develops, how water moves through the watershed, and how much sediment and nutrients leave a field. SWAT+ allows detailed management information to be incorporated into a simulation through scheduled operations, conditional decision tables that respond to simulated conditions, and practices that modify water or constituent transport.

The chapters and practice pages of this section cover:

* [General Management](general-management/README.md): planting, harvest, grazing, kill, tillage, fertilizer, pesticide, burning, and paddy operations.
* [Water Management](water-management/README.md): irrigation, impounded and depressional areas, water transfer, point source loadings, and water allocation.
* [Urban Areas](urban-areas/README.md): runoff from urban areas, regression equations, pollutant buildup and wash-off, and street cleaning.
* [Septic Systems](septic-systems/README.md): the biozone algorithm and the simulation of active and failing systems.
* [Filter Strips and Grassed Waterways](filter-strips-and-grassed-waterways/README.md): sediment and nutrient reduction in filter strips, and grassed waterways.
* [Fixed-efficiency BMPs](conservation-practices/bmp-efficiencies.md): constant fractional reductions of sediment, nitrogen, and phosphorus loads.
* [Structural Practices and Drainage Water Management](conservation-practices/structural-practices.md): contouring, strip cropping, terraces, tile drain installation and control, and impoundments.

[Tile Drainage](../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) flow equations are covered in Section 2.

### Model Implementation

SWAT+ checks management daily in each hydrologic response unit (HRU). Simplified HRUs use decision tables only to start and end plant growth.

* Decision tables in [lum.dtl](../../introduction-1/decision-tables/lum.dtl/README.md) are checked first and act when their conditions are met. Operations in [management.sch](../../introduction-1/landuse-and-management/management.sch/README.md) follow, triggered by calendar date or accumulated heat units.
* Decision tables in [scen\_lu.dtl](../../introduction-1/decision-tables/scen_lu.dtl/README.md) can change land use and conservation practices during a run.
* Water allocation withdraws water at the points listed in [point\_of\_diver.wro](../../introduction-1/water-allocation/point_of_diver.wro/README.md) and delivers it to the users listed in [place\_of\_use.wro](../../introduction-1/water-allocation/place_of_use.wro/README.md), which can return part of it.
* Filter strips, grassed waterways, and the fixed reductions in [bmpuser.str](../../introduction-1/structural-practices/bmpuser.str/README.md) are applied in that order to the loads leaving the HRU.

### Changes from SWAT 2009

* Decision tables can trigger management from simulated conditions, alongside operations scheduled by date or heat units.
* Paddy irrigation, puddling, and weir operations are added.
* The continuous fertilizer operation is removed. Repeated applications use individual operations or decision tables.
* Water allocation between linked sources and users replaces the consumptive water use inputs.
* Tile drainage equations are presented in Section 2 instead of with water management.

### Related literature

* Arabi, M., J. R. Frankenberger, B. E. Engel, and J. G. Arnold. (2008). Representation of agricultural conservation practices with SWAT. *Hydrological Processes*, 22(16), 3042–3055. [DOI](https://doi.org/10.1002/hyp.6890)
* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6 introduction (unnumbered divider page; [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=381)) and Chapter 6:1 introduction, p. 355 ([Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=382)).
