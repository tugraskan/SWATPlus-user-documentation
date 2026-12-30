# Septic Systems

Onsite wastewater systems discharge septic tank effluent directly into a subsurface soil absorption field, where it affects soil water content and percolation through the vadose zone (McCray et al., 2005). SWAT+ adapts the biozone algorithm proposed by Siegrist et al. (2005), which represents the biologically active layer immediately below the infiltrative surface as a distinct control volume situated at the top of soil layer 1 or wedged between soil layers 1 and 2 depending on soil thickness.

Microorganisms in the biozone consume organic matter in septic tank effluent, represented by biochemical oxygen demand (BOD). As total suspended solids (TSS) and microbial plaque accumulate in pore space, hydraulic conductivity declines and can restrict downward drainage; if the biozone becomes saturated, water backs up into overlying layers and can contribute to surface ponding. First-order reactions govern transformations of nitrogen, BOD, and fecal coliform, alongside phosphorus sorption.

* [Biozone algorithm](biozone-algorithm/README.md) — biomass buildup and fate, field capacity, clogging, moisture and percolation, nutrients, BOD, fecal coliform, phosphorus removal, and assumptions.
* [Integration of biozone algorithm](integration-of-biozone-algorithm/README.md) — integrating the biozone layer and simulating active and failing systems.

### Model Implementation

A septic system is assigned to a hydrologic response unit (HRU) through the septic practice pointer in [landuse.lum](../../../introduction-1/landuse-and-management/landuse.lum/sep.md), which links to a record in [septic.str](../../../introduction-1/structural-practices/septic.str/README.md). Each structural record specifies the [operation flag](../../../introduction-1/structural-practices/septic.str/operation.md), [start year](../../../introduction-1/structural-practices/septic.str/yr.md), [biozone depth](../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [biozone thickness](../../../introduction-1/structural-practices/septic.str/thk_bioz.md), [residents](../../../introduction-1/structural-practices/septic.str/residents.md), [drainfield area](../../../introduction-1/structural-practices/septic.str/area.md), [system density](../../../introduction-1/structural-practices/septic.str/sep_dens.md), and a [system type](../../../introduction-1/structural-practices/septic.str/typ.md) referencing effluent chemistry parameters in [septic.sep](../../../introduction-1/databases/septic.sep/README.md) (including [per-capita effluent flow rate](../../../introduction-1/databases/septic.sep/q_rate.md)).

During HRU setup, the septic record is attached before soil-profile initialization so a dedicated biozone soil layer can be placed using the configured depth and thickness. During daily simulation, biozone biological processes execute when the operation flag is nonzero, the simulation year has reached the start year, and the biozone soil temperature is above freezing (0 °C).

Several suspected implementation issues are recorded in the model-issues log: the daily effluent inflow depth used by both soil-water routing and biozone constituent calculations is only initialized to zero (so effluent water and constituent loads do not enter the biozone), deep biozone placement can deallocate soil-layer arrays without recreating them or index past the bottom layer during nutrient transfers, and decision-table septic installation assigns the practice index without creating a biozone layer.

### Changes from SWAT 2009

* SWAT 2009 defined septic tank effluent inflow from per-capita flow rate, household residents, system density, and drainfield area directly inside the septic input routine.
* SWAT+ assigns septic systems through land-use records pointing to shared structural records and effluent chemistry databases, while retaining the biozone layer structure and temperature-gated daily execution.

### Related literature

* Neitsch et al. (2011), Chapter 6:4, pp. 394–395, introduces the onsite wastewater biozone control volume. Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, pp. 394–395](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=421).
* Siegrist et al. (2005), Project No. WU-HT-00-27, developed the biozone algorithm adapted into SWAT (included in the [theory references](../../references.md)).
* McCray et al. (2005), *Ground Water* 43(4):628–639, compiled model parameters for onsite wastewater nutrient transport (included in the [theory references](../../references.md)).
