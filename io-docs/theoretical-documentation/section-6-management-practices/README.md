# Section 6: Management Practices

<figure><img src="../../.gitbook/assets/image (3).png" alt="Four jigsaw-puzzle panels showing cattle grazing near tall grass, a wheel-line irrigation system in a green field with mountains behind, horses grazing in a sunlit pasture, and a ripening grain field"><figcaption></figcaption></figure>

Quantifying the impact of land management and land use on water supply and quality is a primary focus of environmental modeling. Land management changes when plant cover develops, how water moves through the watershed, and how much sediment and nutrients leave a field. SWAT+ allows detailed management information to be incorporated into a simulation through scheduled operations, conditional decision tables that respond to simulated conditions, and practices that modify water or constituent transport.

The chapters and practice pages of this section cover:

* [General Management](general-management/README.md) — planting, harvest, grazing, harvest and kill, kill, tillage (including biological mixing), fertilizer and auto-fertilizer application, pesticide application, burn operations, and paddy irrigation, puddling, and weir operations.
* [Water Management](water-management/README.md) — manual and automatic irrigation, impounded and depressional areas, water transfer, point source loadings, and water allocation balance and conveyance losses.
* [Urban Areas](urban-areas/README.md) — characteristics of urban areas, surface runoff, regression equations, and pollutant buildup and wash-off including street cleaning.
* [Septic Systems](septic-systems/README.md) — the biozone algorithm (bacterial biomass buildup and fate, field capacity, clogging effects on hydraulic conductivity, soil moisture and percolation, nitrogen, biological oxygen demand, fecal coliform, phosphorus removal, and model assumptions) and simulation of active and failing systems.
* [Filter Strips and Grassed Waterways](filter-strips-and-grassed-waterways/README.md) — empirical filter strip sediment and nutrient reduction models, the filter strip model structure in SWAT+, and grassed waterways.
* [Fixed-efficiency BMPs](conservation-practices/bmp-efficiencies.md) — daily load reduction factors applied to sediment, nitrogen, and phosphorus leaving a hydrologic response unit (HRU).
* [Structural Practices and Drainage Water Management](conservation-practices/structural-practices.md) — installation and operation of tile drains, filter strips, grassed waterways, impoundments, and other structural conservation measures.

Subsurface [Tile Drainage](../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) flow equations are documented under Section 2 (Soil Water).

### Model Implementation

Each simulation day, SWAT+ applies explicit calendar-date or heat-unit scheduled operations from [management.sch](../../introduction-1/landuse-and-management/management.sch/README.md) alongside conditional rules from [lum.dtl](../../introduction-1/decision-tables/lum.dtl/README.md) decision tables that evaluate current watershed conditions and trigger management actions. Water allocation uses object-based records in [point_of_diver.wro](../../introduction-1/water-allocation/point_of_diver.wro/README.md) and [place_of_use.wro](../../introduction-1/water-allocation/place_of_use.wro/README.md) to withdraw water from sources, check compensation for unmet demand, deliver water to places of use, and route return flows. Edge-of-field filter strips, grassed waterways, and fixed-efficiency conservation practices from [bmpuser.str](../../introduction-1/structural-practices/bmpuser.str/README.md) are applied daily after upland transport; the fixed-efficiency bacteria removal parameter is currently copied into memory without being used in daily load reductions. Manure allocation links source and receiving-field records from [manure_allo.mnu](../../introduction-1/landuse-and-management/manure_allo.mnu/README.md) and evaluates receiving-field decision tables, although the current source code contains a suspected defect in the manure production update and withdrawal checks (the first-day update indexes source zero and uses the day of month rather than the month index, and the withdrawal test compares a zeroed request against source storage before selecting the source or requested mass). Additional implementation details and known source-code issues are documented on the corresponding chapter and process pages.

### Changes from SWAT 2009

* Expands Section 6 beyond SWAT 2009's three chapters (general management, water management, and urban areas) to include septic systems, filter strips and grassed waterways, fixed-efficiency conservation practices, and structural practices.
* Adds conditional decision-table scheduling alongside ordered calendar-date and heat-unit management operations, and incorporates burning and paddy operations.
* Retires the SWAT 2009 continuous fertilizer operation and legacy monthly consumptive water-use inputs in favor of object-based water allocation (diversion, delivery, compensation, and return routing) and decision-table management.
* Documents subsurface tile drainage flow equations under Section 2 (Soil Water), while covering structural installation and operational controls in this section.

### Related literature

* Arabi, M., J. R. Frankenberger, B. E. Engel, and J. G. Arnold. (2008). Representation of agricultural conservation practices with SWAT. *Hydrological Processes*, 22(16), 3042–3055. [DOI](https://doi.org/10.1002/hyp.6890)
* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6 (Management Practices) divider page. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=381)
