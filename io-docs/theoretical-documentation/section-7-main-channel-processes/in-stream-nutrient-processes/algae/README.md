# Algae

During the day, algae increase the stream's dissolved oxygen concentration via photosynthesis. At night, algae reduce the concentration via respiration. As algae grow and die, they form part of the in-stream nutrient cycle. This section summarizes the equations used to simulate algal growth in the stream.

This section covers:

* [Chlorophyll a](chlorophyll-a.md)
* [Algal Growth](algal-growth/README.md)

### Model Implementation

SWAT+ follows algae as chlorophyll a in the stream water, using coefficients from [nutrients.cha](../../../../introduction-1/channels/nutrients.cha/README.md).

* The algal growth rate is calculated from water temperature, light, and nutrients. It is used to remove dissolved phosphorus from the water.
* In the current calculations, growth, respiration, and settling do not change the chlorophyll a concentration, which is only held within set limits. The respiration rate ([alg\_resp](../../../../introduction-1/channels/nutrients.cha/alg_resp.md)) and settling rate ([alg\_stl](../../../../introduction-1/channels/nutrients.cha/alg_stl.md)) therefore have no effect on it.
* Algae do not change dissolved oxygen or nitrogen concentrations.
* The light averaging option ([q2e\_lt](../../../../introduction-1/channels/nutrients.cha/q2e_lt.md)) is read but not used.

### Changes from SWAT 2009

* SWAT+ keeps the relation between chlorophyll a and algal biomass and the three growth-rate options of SWAT 2009.

### Related literature

* Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.1, p. 468. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=496)
