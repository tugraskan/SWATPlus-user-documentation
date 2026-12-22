# Bacteria In Water Bodies

SWAT+ calculates loading of pathogens and indicator bacteria from land areas in the watershed. Historically, bacteria die-off was the sole biological process modeled in reservoirs. In the current SWAT+ code, reservoir and wetland pathogen decay and routing are not yet executed during simulation, although reservoir pathogen storage is allocated and initialized from input data.

- [Bacteria Decay](bacteria-decay.md) presents the historical first-order, temperature-adjusted water-body die-off equations and documents their unimplemented status and parameter mappings in SWAT+.

### Changes from SWAT 2009

SWAT 2009 simulated daily die-off of persistent and less-persistent bacteria in reservoirs using basin-wide decay constants and a shared temperature adjustment factor. SWAT+ replaces those two fixed bacterial classes with a generalized multi-pathogen database and allocates water and benthic pathogen storage arrays for reservoirs, but leaves water-body pathogen decay, routing, and reservoir pathogen output unimplemented.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 8:5. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=592)
- Bowie, G. L., W. B. Mills, D. B. Porcella, C. L. Campbell, J. R. Pagenkopf, G. L. Rupp, K. M. Johnson, P. W. H. Chan, and S. A. Gherini. (1985). *Rates, Constants, and Kinetic Formulations in Surface Water Quality Modeling* (2nd ed.). EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
