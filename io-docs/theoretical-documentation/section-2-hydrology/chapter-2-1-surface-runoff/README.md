# Chapter 2:1 Surface Runoff

Surface runoff occurs whenever the rate of water application to the ground surface exceeds the rate of infiltration. When water is initially applied to a dry soil, the infiltration rate is usually very high. However, it will decrease as the soil becomes wetter. When the application rate is higher than the infiltration rate, surface depressions begin to fill. If the application rate continues to be higher than the infiltration rate once all surface depressions have filled, surface runoff will commence.

SWAT+ provides two methods for estimating surface runoff volume: the SCS curve number procedure (Soil Conservation Service [SCS], 1972) and the Green & Ampt infiltration method (Green and Ampt, 1911). This chapter covers runoff volume, peak discharge, routing lag, sub-daily hydrographs, and overland run-on across landscape units:

* [2:1.1 Runoff Volume: SCS Curve Number Procedure](2-1.1-runoff-volume-scs-curve-number-procedure/README.md)
* [2:1.2 Runoff Volume: Green & Ampt Infiltration Method](2-1.2-runoff-volume-green-and-ampt-infiltration-method.md)
* [2:1.3 Peak Runoff Rate](2-1.3-peak-runoff-rate/README.md)
* [2:1.4 Surface Runoff Lag](2-1.4-surface-runoff-lag.md)
* [2:1.5 Sub-daily Hydrographs and Unit Hydrograph](2-1.5-unit-hydrograph.md)
* [2:1.6 Run-on and Landscape Routing](2-1.6-landscape-run-on.md)

### Model Implementation

For standard hydrologic response units (HRUs) without a wetland assigned in [surf\_stor](../../../introduction-1/hydrologic-response-units/hru-data.hru/surf_stor.md) of hru-data.hru, SWAT+ chooses between the SCS curve number method (default) and the Green & Ampt infiltration method using [gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md) in codes.bsn. Canopy interception is currently evaluated only under the Green & Ampt option rather than with the curve number method. After snowmelt and incoming landscape run-on are added, SWAT+ calculates runoff volume whenever daily effective precipitation exceeds 0.1 mm, deducts losses into soil cracks if [crack](../../../introduction-1/basin-1/codes.bsn/crack.md) in codes.bsn is enabled, and adds irrigation runoff. Peak runoff rate is calculated from unlagged daily runoff before HRU surface runoff lag is applied later in the daily step. When a sub-daily time step is set in [step](../../../introduction-1/simulation-settings/time.sim/step.md) of time.sim, SWAT+ disaggregates HRU surface runoff using either time-shifted Green & Ampt step runoff or a triangular or gamma unit hydrograph selected by [uhyd](../../../introduction-1/basin-1/codes.bsn/uhyd.md) in codes.bsn. Ponded HRUs bypass the standard surface runoff routine and discharge through wetland routing, while simplified HRUs ([hru-lte.hru](../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md)) run a separate lumped curve-number water balance.

### Changes from SWAT 2009

* The HRU/subbasin tributary-channel transmission loss procedure (SWAT 2009 Section 2:1.5) is not included; channel seepage is simulated only during main-channel routing (see [Transmission Losses](../../section-7-main-channel-processes/water-routing/transmission-losses.md)).
* Overland run-on routing between landscape units was added (see [2:1.6 Run-on and Landscape Routing](2-1.6-landscape-run-on.md)).
* Surface runoff lag runs later in the daily HRU sequence, so peak runoff rate is calculated from unlagged daily runoff.
* Simplified HRUs run an independent lumped curve-number water balance rather than sharing the standard HRU surface runoff routine.

### Related literature

* Green, W. H., and G. A. Ampt. (1911). Studies on soil physics. Part I. The flow of air and water through soils. *The Journal of Agricultural Science*, 4(1), 1–24. [DOI](https://doi.org/10.1017/S0021859600001441)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 2, Chapter 1 (Surface Runoff), pp. 98–121. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=121)
* Soil Conservation Service (SCS). (1972). *National Engineering Handbook*, Section 4: Hydrology, Chapters 4–10. U.S. Department of Agriculture.
