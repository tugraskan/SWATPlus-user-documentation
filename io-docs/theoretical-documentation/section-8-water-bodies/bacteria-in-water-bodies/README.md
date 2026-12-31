# Bacteria In Water Bodies

Pathogens and indicator bacteria reach water bodies from land areas in the watershed. In reservoirs, bacteria die-off is the only process described.

- [Bacteria Decay](bacteria-decay.md) presents the first-order, temperature-adjusted water-body die-off equations and documents their current implementation status and parameter mappings in SWAT+.

### Model Implementation

SWAT+ replaces the two bacteria classes with a multi-pathogen database, [pathogens.pth](../../../introduction-1/databases/pathogens.pth/README.md), and reads initial reservoir counts through [initial.res](../../../introduction-1/reservoirs/initial.res/README.md). It does not currently simulate die-off or routing of pathogens in reservoirs or wetlands, or write reservoir pathogen output.

### Changes from SWAT 2009

- SWAT 2009's persistent and less-persistent classes and basin-wide die-off constants are replaced by per-pathogen database values.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 8:5, p. 563. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=592)
- Bowie, G. L., W. B. Mills, D. B. Porcella, C. L. Campbell, J. R. Pagenkopf, G. L. Rupp, K. M. Johnson, P. W. H. Chan, and S. A. Gherini. (1985). *Rates, Constants, and Kinetic Formulations in Surface Water Quality Modeling* (2nd ed.). EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
