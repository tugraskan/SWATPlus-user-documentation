# Bacteria Routing

Bacteria and other pathogens washed from land areas can reach streams and travel downstream, where they affect whether water is safe for drinking, recreation, and shellfish harvesting. SWAT 2009 modeled their die-off in the stream, and its theory report also describes their exchange with streambed sediment.

This section covers:

* [Bacteria Decay](bacteria-decay.md)
* [Bacteria Sediment](bacteria-sediment.md)

### Model Implementation

SWAT+ does not currently carry bacteria through channels. The loads that leave land areas are set to zero before they reach the stream, and channel outflow carries no bacteria. The channel die-off calculation is called, but its condition is never met, so it does not run.

Exchange of bacteria between the water and streambed sediment is not included.

### Changes from SWAT 2009

* SWAT+ can list any number of pathogens instead of one persistent and one less persistent group.

### Related literature

* Bowie, G. L., W. B. Mills, D. B. Porcella, C. L. Campbell, J. R. Pagenkopt, G. L. Rupp, K. M. Johnson, P. W. H. Chan, and S. A. Gherini. (1985). *Rates, Constants, and Kinetic Formulations in Surface Water Quality Modeling* (2nd ed.). EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:5, pp. 505–508. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=533)
