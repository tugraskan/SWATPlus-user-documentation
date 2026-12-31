# Biozone Algorithm

The biozone receives wastewater effluent from the septic drainfield and percolating water from overlying soil layers. Live microorganisms grow by consuming organic matter (BOD), while respiration, mortality, and detachment by percolating water remove live biomass. Dead biomass and retained effluent solids accumulate as plaque, occupying pore space and reducing soil porosity.

As live biomass grows, it increases biozone field capacity; as plaque accumulates, it lowers saturation capacity. When field capacity converges on saturation capacity, the biozone can no longer drain effectively and transitions to hydraulic failure. Soil moisture and percolation couple directly to nitrogen, BOD, and fecal coliform transformations and to phosphorus sorption.

* [Buildup of live bacterial biomass](buildup-of-live-bacterial-biomass.md)
* [Fate and transport of bacterial biomass](fate-and-transport-of-bacterial-biomass.md)
* [Field capacity](field-capacity.md)
* [Clogging effect on hydraulic conductivity](clogging-effect-on-hydraulic-conductivity.md)
* [Soil moisture and percolation](soil-moisture-and-percolation.md)
* [Nitrogen, BOD, and fecal coliform](nitrogen-bod-fecal-coliform.md)
* [Phosphorus removal](phosphorus-removal.md)
* [Model assumptions](model-assumptions.md)

### Model Implementation

Soil-profile water properties and porosity are initialized first, followed by biozone placement using the configured [depth](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md) and [thickness](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md). During daily simulation, soil-water routing executes before the biozone biological step, which runs when the [operation flag](../../../../introduction-1/structural-practices/septic.str/operation.md) is nonzero, the simulation year reaches the configured start year, and the biozone soil temperature exceeds freezing.

In the active branch, field capacity updates using the biomass increment carried in from the prior active call and the [linear](../../../../introduction-1/structural-practices/septic.str/fc_lin.md) and [exponential](../../../../introduction-1/structural-practices/septic.str/fc_exp.md) coefficients scaled by [biomass density](../../../../introduction-1/structural-practices/septic.str/bm_dens.md). Saturation capacity updates from initial porosity and accumulated plaque (which incorporates [suspended solids](../../../../introduction-1/databases/septic.sep/tss.md) scaled by the [plaque conversion factor](../../../../introduction-1/structural-practices/septic.str/tds_conv.md)), and the failure threshold is checked before biological updates proceed. Downward drainage uses the biozone soil layer's [saturated hydraulic conductivity](../../../../introduction-1/soils/soils.sol/soil_k.md), and the [repair delay](../../../../introduction-1/structural-practices/septic.str/t_fail.md) governs the failing-system timer.

Several known implementation issues affect this algorithm and are recorded in the model-issues log: daily effluent inflow remains zero because it has no nonzero producer; the active travel-time expression subtracts field capacity (mm) from travel time (hr); biozone percolation is saved before routing adjustments without a daily reset; hydraulic failure is stored on the shared structural record across HRUs; and the failing-system timer never starts from zero upon transition to failure.

### Changes from SWAT 2009

* SWAT 2009 coupled live biomass, plaque, dynamic storage properties, percolation, and reactivation after a fixed failure duration.
* SWAT+ preserves the core biozone equations and failure-recovery structure while adding safeguards that keep daily plaque increments nonnegative and cap the BOD reaction rate at 4 per day.

### Related literature

* Neitsch et al. (2011), Chapter 6:4, pp. 395–398, presents the biozone mass-balance, plaque, and storage-capacity equations. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 395–398](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=422).
* Siegrist et al. (2005), Project No. WU-HT-00-27, developed the underlying biozone model (included in the [theory references](../../../references.md)).
