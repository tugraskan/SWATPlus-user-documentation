# Nitrogen Cycle

In aerobic water, there is a stepwise transformation from organic nitrogen to ammonia, to nitrite, and finally to nitrate. Organic nitrogen may also be removed from the stream by settling. This section summarizes the equations used to simulate the nitrogen cycle in the stream.

- [Organic Nitrogen](organic-nitrogen.md) covers hydrolysis and settling.
- [Ammonium](ammonium.md) covers nitrification, benthic release, and algal uptake.
- [Nitrite](nitrite.md) covers the intermediate step of nitrification.
- [Nitrate](nitrate.md) covers the final product and its uptake by algae.

### Changes from SWAT 2009

SWAT+ keeps the QUAL2E reaction sequence and temperature factors. Its solver leaves the nitrogen concentrations unchanged within a reach, apart from benthic ammonium release. A basin option can replace the nitrogen results with a simplified exchange between nitrate and organic nitrogen.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
