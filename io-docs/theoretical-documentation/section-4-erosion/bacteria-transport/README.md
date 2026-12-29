# Bacteria Transport

The transport of pathogenic bacteria from land areas into streams and water bodies is a matter of concern in some watersheds. Excessive loading of bacteria into streams and water bodies can contaminate drinking water and cause outbreaks of infection among human populations using the water. This chapter reviews the algorithms governing movement of bacteria from land areas to the stream network.

The pages in this chapter cover:

* [Bacteria in Surface Runoff](bacteria-in-surface-runoff.md) — dissolved pathogen extraction into surface runoff.
* [Bacteria Attached to Sediment in Surface Runoff](bacteria-attached-to-sediment-in-surface-runoff/README.md) — sediment-bound pathogen loading and its [Enrichment Ratio](bacteria-attached-to-sediment-in-surface-runoff/enrichment-ratio.md).
* [Bacteria Lag in Surface Runoff](bacteria-lag-in-surface-runoff.md) — theoretical lag equations for dissolved and sediment-attached bacteria in surface runoff.

### Model Implementation

Each simulation day within a hydrologic response unit (HRU), when at least one pathogen constituent is configured, SWAT+ runs pathogen leaching through the soil profile (see [Bacteria Leaching](../../section-3-nutrients-pesticides/bacteria/leaching.md)), surface runoff and sediment-attached pathogen transport, and foliar wash-off and die-off/regrowth (see [Bacteria (Section 3)](../../section-3-nutrients-pesticides/bacteria/README.md)).

In the current source code, several discrepancies affect pathogen transport: the surface runoff and sediment-attachment loop reads a fixed HRU initialization pointer instead of each pathogen's database index (so every pathogen in the loop reuses the same parameter row); surface runoff lag is not implemented for pathogen loads; and outgoing HRU surface, lateral, tile, recharge, and total hydrographs are explicitly zeroed for pathogens. Additional details are documented on the individual process pages linked above.

### Changes from SWAT 2009

* Replaces the hardwired persistent and less-persistent bacteria pools with a general constituent array supporting user-defined pathogens.
* Uses the shared daily storm enrichment ratio for sediment-attached pathogen transport.

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading functions for assessment of water pollution from nonpoint sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:4, p. 291. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=316)
* Williams, J. R., and R. W. Hann. (1978). *Optimal operation of large agricultural watersheds with water quality constraints*. Texas Water Resources Institute, Technical Report No. 96.
