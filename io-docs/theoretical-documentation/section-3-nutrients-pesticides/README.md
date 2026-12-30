# Section 3: Nutrients/Pesticides

<figure><img src="../../.gitbook/assets/image.png" alt="Puzzle pieces showing an insect on a leaf, a grain field below mountains, a rooster, and a tilled field"><figcaption></figcaption></figure>

The fate and transport of nutrients and pesticides in a watershed depend on the transformations these compounds undergo in the soil environment. SWAT+ models the complete nutrient cycle for nitrogen and phosphorus, the degradation of applied pesticides, and the die-off, regrowth, and movement of pathogenic bacteria. It can also simulate soil organic carbon explicitly.

The chapters of this section cover:

* [Chapter 3:1 Nitrogen](chapter-3-1-nitrogen/README.md)
* [Chapter 3:2 Phosphorus](phosphorus/README.md)
* [Chapter 3:3 Pesticides](pesticides/README.md)
* [Chapter 3:4 Bacteria](bacteria/README.md)
* [Chapter 3:5 Carbon](carbon/README.md)

Transport of these materials with runoff and sediment is covered in [Section 4: Erosion](../section-4-erosion/README.md).

### Model Implementation

SWAT+ updates these processes daily in each hydrologic response unit (HRU). Simplified HRUs do not simulate them.

* Nitrogen and phosphorus are simulated in every HRU.
* Only the pesticides and pathogens listed in [constituents.cs](../../introduction-1/constituents/constituents.cs.md) are simulated. Their properties come from [pesticide.pes](../../introduction-1/databases/pesticide.pes/README.md), [pest\_metabolite.pes](../../introduction-1/databases/pest_metabolite.pes/README.md), and [pathogens.pth](../../introduction-1/databases/pathogens.pth/README.md).
* The [carbon](../../introduction-1/basin-1/codes.bsn/carbon.md) setting in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md) selects static soil organic matter or a dynamic five-pool carbon model. A third setting is reserved and not yet implemented; choosing it runs no residue decomposition or organic matter mineralization.
* The [soil\_p](../../introduction-1/basin-1/codes.bsn/soil_p.md) setting in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md) selects the original inorganic phosphorus routine or that of Vadas and White (2010).

The option to move nitrate and phosphorus from gridded groundwater back into the soil currently transfers nothing.

### Changes from SWAT 2009

* A user-defined list of pathogens replaces the two fixed bacteria populations (less persistent and persistent).
* Pesticide degradation can produce metabolites (daughter compounds), which are also tracked.
* Soil carbon can be simulated with a five-pool model based on CENTURY instead of a single pool.
* The Vadas and White (2010) phosphorus routine is available as an option.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 3 introduction. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=205)
