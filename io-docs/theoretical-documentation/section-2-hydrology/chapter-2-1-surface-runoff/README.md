# Chapter 2:1 Surface Runoff

Surface runoff occurs whenever the rate of water application to the ground surface exceeds the rate of infiltration. When water is initially applied to a dry soil, the infiltration rate is usually very high. However, it will decrease as the soil becomes wetter. When the application rate is higher than the infiltration rate, surface depressions begin to fill. If the application rate continues to be higher than the infiltration rate once all surface depressions have filled, surface runoff will commence.

SWAT+ provides two methods for estimating surface runoff volume: the SCS curve number procedure (Soil Conservation Service [SCS], 1972) and the Green & Ampt infiltration method (Green and Ampt, 1911). The sections of this chapter cover:

* [2:1.1 Runoff Volume: SCS Curve Number Procedure](2-1.1-runoff-volume-scs-curve-number-procedure/README.md)
* [2:1.2 Runoff Volume: Green & Ampt Infiltration Method](2-1.2-runoff-volume-green-and-ampt-infiltration-method.md)
* [2:1.3 Peak Runoff Rate](2-1.3-peak-runoff-rate/README.md)
* [2:1.4 Surface Runoff Lag](2-1.4-surface-runoff-lag.md)
* [2:1.5 Sub-daily Hydrographs and Unit Hydrograph](2-1.5-unit-hydrograph.md)
* [2:1.6 Run-on and Landscape Routing](2-1.6-landscape-run-on.md)

### Model Implementation

SWAT+ calculates surface runoff each day for every standard hydrologic response unit (HRU), from rain, snowmelt, and any surface run-on.

* The [gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md) setting in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/README.md) selects the curve number method (the default) or the Green & Ampt method. Green & Ampt needs sub-daily precipitation, with a matching time step set by [step](../../../introduction-1/simulation-settings/time.sim/step.md) in time.sim.
* If the [crack](../../../introduction-1/basin-1/codes.bsn/crack.md) setting is on, part of the runoff can be lost into soil cracks. Runoff from irrigation is then added.
* The [sed\_det](../../../introduction-1/basin-1/codes.bsn/sed_det.md) setting selects how the peak runoff rate is calculated.
* With a sub-daily time step, Green & Ampt runoff is calculated for each step and delayed by the time of concentration. Curve number runoff is a daily total, so a unit hydrograph spreads it over time. The [uhyd](../../../introduction-1/basin-1/codes.bsn/uhyd.md) setting selects the shape of that hydrograph.
* An HRU with a wetland or paddy, assigned in [surf\_stor](../../../introduction-1/hydrologic-response-units/hru-data.hru/surf_stor.md), does not use these runoff methods. Its runoff is the water released from surface storage.
* Simplified HRUs, described in [hru-lte.hru](../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md), always use a curve number calculation.

### Changes from SWAT 2009

* Runoff from one land area can run onto another before it reaches a channel.
* Peak runoff rate is calculated by default with the NRCS dimensionless hydrograph. The SWAT 2009 modified rational method is an option.
* Unit hydrographs spread curve number runoff over sub-daily time steps.
* Transmission losses from tributary channels are not simulated. Seepage from the main channels is described in [Transmission Losses](../../section-7-main-channel-processes/water-routing/transmission-losses.md).

### Related literature

* Green, W. H., and G. A. Ampt. (1911). Studies on soil physics. Part I. The flow of air and water through soils. *The Journal of Agricultural Science*, 4(1), 1–24. [DOI](https://doi.org/10.1017/S0021859600001441)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 2, Chapter 1 (Surface Runoff), pp. 98–121. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=121)
* Soil Conservation Service (SCS). (1972). *National Engineering Handbook*, Section 4: Hydrology, Chapters 4–10. U.S. Department of Agriculture.
