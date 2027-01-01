# 2:1.3 Peak Runoff Rate

The peak runoff rate is the maximum runoff flow rate that occurs with a given rainfall event. It indicates the erosive power of a storm and is used to predict sediment loss.

One common way to estimate it is the rational method, which is widely used in the design of ditches, channels, and storm water control systems. If rain of a steady intensity continues long enough, the runoff rate increases until the time of concentration, when the entire area is contributing flow at the outlet. Another way is to use a unit hydrograph, which describes how a given depth of runoff is spread over time.

The sections of this topic cover:

* [2:1.3.1 Time of Concentration](2-1.3.1-time-of-concentration/README.md): travel time over land and through tributary channels.
* [2:1.3.4 Peak Rate Options](2-1.3.4-peak-rate-options.md): the two methods available for calculating the peak runoff rate.

### Model Implementation

SWAT+ calculates a peak runoff rate for each hydrologic response unit (HRU) on days with surface runoff. The result is used to estimate soil erosion.

* The [sed\_det](../../../../introduction-1/basin-1/codes.bsn/sed_det.md) setting in [codes.bsn](../../../../introduction-1/basin-1/codes.bsn/README.md) selects the method. The default is the NRCS dimensionless hydrograph, with a peak rate factor entered as [adj\_pkrt\_sed](../../../../introduction-1/basin-1/parameters.bsn/adj_pkrt_sed.md) in [parameters.bsn](../../../../introduction-1/basin-1/parameters.bsn/README.md). The other option is the modified rational method, based on the share of the day's rain that falls in the wettest half hour.
* The time of concentration is calculated once, during setup.
* Simplified HRUs, described in [hru-lte.hru](../../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md), use a triangular hydrograph and add lateral flow and base flow to the peak.

### Changes from SWAT 2009

* The NRCS dimensionless hydrograph is the default method. SWAT 2009 used only the modified rational method.
* The length of the tributary channel is estimated from the area of the HRU. SWAT 2009 used the channel length of the subbasin, scaled by the share of the subbasin in the HRU.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:1.3, Eq. 2:1.3.1 and §§2:1.3.2–2:1.3.4, pp. 110–115. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=133)
