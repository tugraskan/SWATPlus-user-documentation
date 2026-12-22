# Optimal Growth

For each day of simulation, SWAT+ computes potential plant growth—the biomass accumulation, leaf expansion, canopy height, root extension, and potential water and nutrient demands that would occur under adequate water, nutrients, soil aeration, and temperature. Species-specific growth responses are governed by parameters in the plant growth database.

In SWAT+, an HRU hosts a community of one or more plant species. Daily community state variables—including summed leaf area index, total community biomass pools by plant organ, and maximum canopy height—are aggregated before individual species intercept solar radiation and execute transpiration and growth.

This chapter reviews [Potential Growth](potential-growth/README.md), [Water Uptake by Plants](water-uptake-by-plants/README.md), [Nutrient Uptake by Plants](nutrient-uptake-by-plants/README.md), and [Crop Yield](crop-yield.md).

### Changes from SWAT 2009

SWAT 2009 computed potential growth for one land cover per HRU. SWAT+ sums leaf area and organ masses over the plant community each day, shares potential transpiration among the plants in proportion to leaf area, and then grows each plant separately.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 5:2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Monteith, J.L. 1977. Climate and the efficiency of crop production in Britian. Phil. Trans. Res. Soc. London Ser. B 281:277-329.
