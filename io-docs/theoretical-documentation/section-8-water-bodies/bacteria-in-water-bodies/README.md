# Bacteria In Water Bodies

SWAT+ calculates loading of pathogens and indicator bacteria from land areas in the watershed. In the conceptual water-body representation, bacteria die-off is the sole biological process modeled in reservoirs.

- [Bacteria Decay](bacteria-decay.md) presents the first-order, temperature-adjusted water-body die-off equations and documents their current implementation status and parameter mappings in SWAT+.

### Model Implementation

SWAT+ generalizes the two fixed bacterial classes from SWAT 2009 into a multi-pathogen database configured in [pathogens.pth](../../../introduction-1/databases/pathogens.pth/README.md), allocates water and benthic pathogen storage arrays for reservoirs, and loads initial counts from [initial.res](../../../introduction-1/reservoirs/initial.res/README.md). However, reservoir and wetland pathogen decay, transport routing, and reservoir pathogen output are not yet executed during simulation in the current source, and reservoirs with operational start delays skip initialization.

### Changes from SWAT 2009

- SWAT 2009 simulated daily die-off of persistent and less-persistent bacteria in reservoirs using basin-wide decay constants and a shared temperature adjustment factor.
- SWAT+ replaces those two fixed bacterial classes with a generalized multi-pathogen database supporting per-pathogen water-body parameters and allocates water and benthic pathogen storage arrays for reservoirs.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 8:5, p. 563. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=592)
- Bowie, G. L., W. B. Mills, D. B. Porcella, C. L. Campbell, J. R. Pagenkopf, G. L. Rupp, K. M. Johnson, P. W. H. Chan, and S. A. Gherini. (1985). *Rates, Constants, and Kinetic Formulations in Surface Water Quality Modeling* (2nd ed.). EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
