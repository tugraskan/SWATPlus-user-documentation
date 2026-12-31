# Integration of Biozone Algorithm

A septic hydrologic response unit (HRU) represents either a single onsite wastewater system or a lumped group of systems sharing similar soil type, land cover, and slope. In the grouped representation, systems share one modeled soil profile and a daily effluent load without locating individual drainfields inside the HRU.

The biozone connects septic tank effluent to the HRU soil-water and nutrient balances. Its upper boundary is set at the drainfield discharge depth and its lower boundary at that depth plus biozone thickness. Conceptually, daily effluent enters the biozone directly, and percolation transports water and dissolved constituents into underlying soil layers. Effluent chemistry—including biochemical oxygen demand (BOD), total suspended solids (TSS), nitrogen species, phosphorus species, and fecal coliform—is assigned by treatment-system type (conventional, advanced, or untreated).

* [Simulating active and failing systems](simulating-active-and-failing-systems.md)

### Model Implementation

Each HRU links to a structural septic record through [landuse.lum](../../../../introduction-1/landuse-and-management/landuse.lum/sep.md). Before soil-profile initialization runs, the structural record is attached to the HRU so soil setup can align soil-layer boundaries with the configured [biozone depth](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md) and [thickness](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md). Within the existing profile, layers are searched starting at layer 2 using a 25.4 mm boundary-proximity tolerance: depths farther than 25.4 mm from existing boundaries trigger layer splits at the top and bottom of the biozone, while closer depths snap to the adjacent boundary.

Effluent chemistry is selected via the [system type](../../../../introduction-1/structural-practices/septic.str/typ.md) index into [septic.sep](../../../../introduction-1/databases/septic.sep/README.md). During daily simulation, soil-water routing adds septic inflow at the biozone layer when the [operation flag](../../../../introduction-1/structural-practices/septic.str/operation.md) is nonzero and the layer is above freezing. Afterward, the biozone biological routine converts effluent and percolation depths to cubic meters over the full HRU area (10 m³ per mm-ha) when the [start year](../../../../introduction-1/structural-practices/septic.str/yr.md) has been reached and biozone soil temperature exceeds freezing.

Several suspected implementation issues are recorded in the model-issues log: the daily effluent depth stays zero (leaving [per-capita flow rate](../../../../introduction-1/databases/septic.sep/q_rate.md) and [resident count](../../../../introduction-1/structural-practices/septic.str/residents.md) unused in effluent volume generation), decision-table septic installation updates the record pointer without splitting a biozone soil layer, boundary snapping alters layer depth without updating thickness, and a biozone extending past the deepest soil layer risks deallocating HRU layer arrays without recreating them or indexing past the bottom layer during ammonium and phosphorus transfers.

### Changes from SWAT 2009

* SWAT 2009 generated septic HRUs through ArcSWAT using a dedicated septic input file and water-quality database table.
* SWAT+ configures septic systems through land-use pointers referencing shared structural records and a separate effluent chemistry database, while integrating the biozone soil layer during HRU soil initialization.

### Related literature

* Neitsch et al. (2011), Section 6:4.2, pp. 402–403, describes integration of the biozone algorithm into SWAT (no numbered equations). Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 402–403](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=429).
* Neitsch et al. (2010), *Soil and Water Assessment Tool Input/Output File Documentation*, is cited in Section 6:4.2 for legacy septic input parameters (included in the [theory references](../../../references.md)).
