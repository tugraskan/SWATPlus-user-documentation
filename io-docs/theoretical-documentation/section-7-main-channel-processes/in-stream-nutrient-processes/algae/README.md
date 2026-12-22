# Algae

During the day, algae increase the stream's dissolved oxygen concentration via photosynthesis. At night, algae reduce the concentration via respiration. As algae grow and die, they form part of the in-stream nutrient cycle. This section summarizes the equations used to simulate algal growth in the stream.

- [Chlorophyll *a*](chlorophyll-a.md) relates chlorophyll to algal biomass.
- [Algal Growth](algal-growth/README.md) describes the biomass balance and its growth, respiration, and settling rates.

### Changes from SWAT 2009

SWAT+ keeps the QUAL2E relationships for algae. It omits the exchange of nitrogen and oxygen between algae and the water, and its solver leaves algal biomass unchanged within a reach.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
