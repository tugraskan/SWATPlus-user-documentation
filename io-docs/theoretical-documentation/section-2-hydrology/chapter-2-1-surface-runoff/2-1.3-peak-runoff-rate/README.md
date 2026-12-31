# 2:1.3 Peak Runoff Rate

The peak runoff rate is the maximum runoff flow rate that occurs with a given rainfall event. It serves as an indicator of the erosive power of a storm and is used to predict sediment loss. Conceptually, the SWAT peak-rate framework originated from the rational method, which assumes that under steady rainfall the runoff rate increases until the time of concentration, when the entire contributing area is draining to the outlet.

This section covers:

* **[2:1.3.1 Time of Concentration](2-1.3.1-time-of-concentration/README.md)** — overland and tributary-channel travel times summed to the total time of concentration.
* **[2:1.3.4 Peak Rate Options](2-1.3.4-peak-rate-options.md)** — the NRCS dimensionless unit hydrograph (default) and the half-hour rainfall intensity / modified rational method.

### Model Implementation

SWAT+ computes peak runoff rate for each hydrologic response unit (HRU) using HRU [area](../../../../introduction-1/connectivity/hru.con/area.md) from the HRU connectivity file, estimating each unit's tributary channel length directly from its area rather than scaling a subbasin channel. Peak runoff is evaluated on daily surface runoff before surface runoff lag is applied.

The calculation method is chosen with [sed\_det](../../../../introduction-1/basin-1/codes.bsn/sed_det.md) in the basin codes file. By default, SWAT+ applies the NRCS dimensionless unit hydrograph using the peak rate factor from [adj\_pkrt\_sed](../../../../introduction-1/basin-1/parameters.bsn/adj_pkrt_sed.md) in the basin parameters file (note that the default factor of 1.0 yields peak rates roughly 484 times smaller than the standard SCS factor of 484, which appears to be a model defect). Selecting the alternative option applies the half-hour rainfall intensity / modified rational method. Ponded wetland flushing always evaluates the NRCS expression regardless of the watershed peak-rate option.

### Changes from SWAT 2009

* Moves peak runoff estimation from the subbasin scale to individual HRUs and estimates tributary channel length directly from HRU area.
* Introduces the NRCS dimensionless unit hydrograph as the default peak-rate method alongside the modified rational method.
* Retires the standalone runoff coefficient (§2:1.3.2, Eq. 2:1.3.15) and rainfall intensity (§2:1.3.3, Eqs. 2:1.3.16–2:1.3.19) equations, and omits the lower-bound constraint on the rainfall fraction during the time of concentration under the modified rational option.
* Evaluates peak runoff rate on unlagged daily surface runoff before surface runoff lag is applied.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:1.3, Eq. 2:1.3.1 and §§2:1.3.2–2:1.3.4, pp. 110–115. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=133)
