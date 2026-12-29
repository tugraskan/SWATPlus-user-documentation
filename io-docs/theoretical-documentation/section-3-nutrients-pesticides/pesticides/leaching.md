# Leaching

Highly water-soluble pesticides can be transported with percolation deep into the soil profile and potentially pollute shallow groundwater systems. The amount of pesticide that moves depends on how strongly the compound sorbs to soil organic carbon, its solubility, and the volume of water leaving each soil layer.

The algorithm that calculates pesticide leaching also solves for the loss of dissolved pesticide in surface runoff, lateral flow and, where drainage is simulated, tile flow. Its equations are owned by [Movement of Soluble Pesticide](../../section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md) in Section 4, and they are not repeated here. Pesticide percolating out of the lowest soil layer leaves the HRU as the percolation (deep leaching) load.

### Model Implementation

SWAT+ calculates the pesticide moving with percolation, surface runoff, lateral flow, and tile flow together, once a day for each hydrologic response unit (HRU). The equations are on the [Movement of Soluble Pesticide](../../section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md) page.

### Changes from SWAT 2009

* Dissolved pesticide can also leave with tile drainage.

### Related literature

* Leonard, R. A., and R. D. Wauchope. (1980). Chapter 5: The pesticide submodel. In W. G. Knisel (ed.), *CREAMS: A field-scale model for chemicals, runoff, and erosion from agricultural management systems* (Conservation Research Report No. 26, pp. 88–112). U.S. Department of Agriculture.
* Leonard, R. A., W. G. Knisel, and D. A. Still. (1987). GLEAMS: Groundwater loading effects of agricultural management systems. *Transactions of the ASAE*, 30, 1403–1418.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:3.3, p. 225, and §4:3.2, pp. 282–285. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=249)
