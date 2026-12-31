# Leaching

Highly water-soluble pesticides can be transported with percolation deep into the soil profile and potentially pollute shallow groundwater systems. The amount of pesticide that moves depends on how strongly the compound sorbs to soil organic carbon, its solubility, and the volume of water leaving each soil layer.

### Model Implementation

SWAT+ calculates the pesticide moving with percolation, surface runoff, lateral flow, and tile flow together, once a day for each hydrologic response unit (HRU). The equations are on the [Movement of Soluble Pesticide](../../section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md) page.

Pesticide that percolates out of the lowest soil layer leaves the HRU and is reported as the deep percolation load.

### Changes from SWAT 2009

* Dissolved pesticide can also leave with tile drainage.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:3.3, p. 225, and §4:3.2, pp. 282–285. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=249)
