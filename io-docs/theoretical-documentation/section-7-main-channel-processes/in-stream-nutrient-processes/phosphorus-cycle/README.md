# Phosphorus Cycle

The phosphorus cycle is similar to the nitrogen cycle. The death of algae transforms algal phosphorus into organic phosphorus. Organic phosphorus is mineralized to soluble phosphorus which is available for uptake by algae. Organic phosphorus may also be removed from the stream by settling. This section summarizes the equations used to simulate the phosphorus cycle in the stream.

- [Organic Phosphorus](organic-phosphorus.md) covers mineralization and settling.
- [Inorganic/Soluble Phosphorus](inorganic-soluble-phosphorus.md) covers benthic release and algal uptake.

### Changes from SWAT 2009

SWAT+ keeps the QUAL2E balance for soluble phosphorus and applies it over the travel time of the reach. Its solver leaves organic phosphorus unchanged. A basin option can replace both results with a simplified exchange.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
